"""Paid courses: overview, lesson pages, the paywall and the course checkout.

Lesson 1 of each course is free. The other lessons need a paid order for the course
product (its Lemon Squeezy variant is set in LEMONSQUEEZY_COURSE_VARIANT_ID)."""
import os
from urllib.parse import urlparse

import requests
from flask import Blueprint, abort, current_app, flash, jsonify, redirect, render_template, request, session, url_for

from auth_payment import _db, current_user, login_required, require_csrf
from courses_data import COURSES, get_course

courses_bp = Blueprint("courses", __name__)
LEMON_API = "https://api.lemonsqueezy.com/v1/checkouts"


def courses_enabled():
    """Courses are hidden unless COURSES_ENABLED=1 is set in the server environment."""
    return os.environ.get("COURSES_ENABLED", "0").strip() == "1"


@courses_bp.app_context_processor
def _courses_context():
    return {"courses_enabled": courses_enabled()}


@courses_bp.before_request
def _hide_courses_when_disabled():
    if not courses_enabled():
        abort(404)


def has_course_access(user_id, slug=None):
    """True when the user has a paid order for the course product."""
    variant = os.environ.get("LEMONSQUEEZY_COURSE_VARIANT_ID", "")
    if not user_id or not variant:
        return False
    with _db() as conn:
        row = conn.execute(
            "SELECT 1 FROM premium_orders WHERE user_id = ? AND variant_id = ? AND status = 'paid' LIMIT 1",
            (user_id, variant),
        ).fetchone()
    return row is not None


def course_lesson_keys():
    """Every completion key a course lesson can use. Imported by app.py."""
    return [f"course:{c['slug']}:{l['number']}" for c in COURSES.values() for l in c["lessons"]]


@courses_bp.get("/courses")
def courses_home():
    return render_template("courses.html", courses=list(COURSES.values()))


@courses_bp.get("/courses/<slug>")
def course_overview(slug):
    course = get_course(slug) or abort(404)
    user = current_user()
    paid = has_course_access(user["id"]) if user else False
    return render_template("course_overview.html", course=course, paid=paid, signed_in=bool(user))


@courses_bp.get("/courses/<slug>/lesson/<int:number>")
def course_lesson(slug, number):
    course = get_course(slug) or abort(404)
    lesson = next((l for l in course["lessons"] if l["number"] == number), None)
    if lesson is None:
        abort(404)
    user = current_user()
    paid = has_course_access(user["id"]) if user else False
    if not lesson["free"] and not paid:
        return render_template("course_paywall.html", course=course, lesson=lesson, signed_in=bool(user))
    return render_template("course_lesson.html", course=course, lesson=lesson,
                           lessons=course["lessons"], signed_in=bool(user))


@courses_bp.post("/buy-course")
@login_required
@require_csrf
def buy_course():
    user = current_user()
    if has_course_access(user["id"]):
        flash("You already have access to this course.", "success")
        return redirect(url_for("account.account_home"))

    api_key = os.environ.get("LEMONSQUEEZY_API_KEY", "")
    store_id = os.environ.get("LEMONSQUEEZY_STORE_ID", "")
    variant_id = os.environ.get("LEMONSQUEEZY_COURSE_VARIANT_ID", "")
    site_url = os.environ.get("SITE_URL", "").rstrip("/")
    if not all((api_key, store_id, variant_id, site_url)):
        current_app.logger.error("Course checkout configuration is incomplete.")
        flash("Checkout is not configured yet. Please try again later.", "error")
        return redirect(url_for("courses.courses_home"))

    payload = {
        "data": {
            "type": "checkouts",
            "attributes": {
                "checkout_data": {
                    "email": user["email"],
                    "custom": {"user_id": str(user["id"]), "product_key": "course_calculation_forcing_moves"}
                },
                "product_options": {
                    "redirect_url": site_url + url_for("courses.courses_home"),
                    "receipt_button_text": "Return to ChessArenaX",
                    "receipt_thank_you_note": "Thank you. Your course will unlock after payment is confirmed."
                }
            },
            "relationships": {
                "store": {"data": {"type": "stores", "id": str(store_id)}},
                "variant": {"data": {"type": "variants", "id": str(variant_id)}}
            }
        }
    }
    try:
        response = requests.post(
            LEMON_API,
            headers={
                "Accept": "application/vnd.api+json",
                "Content-Type": "application/vnd.api+json",
                "Authorization": "Bearer " + api_key,
            },
            json=payload,
            timeout=20,
        )
        response.raise_for_status()
        checkout_url = response.json()["data"]["attributes"]["url"]
        parsed = urlparse(checkout_url)
        if parsed.scheme != "https" or not parsed.netloc.endswith("lemonsqueezy.com"):
            raise ValueError("Unexpected checkout host returned by provider")
        return redirect(checkout_url, code=303)
    except (requests.RequestException, KeyError, ValueError) as exc:
        current_app.logger.exception("Could not create course checkout: %s", exc)
        flash("We could not start checkout. Please try again later.", "error")
        return redirect(url_for("courses.courses_home"))

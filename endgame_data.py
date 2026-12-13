"""ChessArenaX Endgame Mastery: 15 guided lessons.

Each lesson has a legal, replayable main line and a separate defensive variation.
Every SAN move is checked with python-chess (see tools/check_lessons.py in the
project) and reviewed with a Stockfish engine (see validate_project.py).
"""

LESSONS = [{'id': 1,
  'module': 'King and Pawn Endgames',
  'title': 'Shouldering',
  'level': 'Beginner',
  'player': 'w',
  'fen': '8/8/5k2/8/3PK3/8/8/8 w - - 0 1',
  'objective': 'Combine shouldering and opposition to drive the defending king away from the pawn’s route '
               'and promote.',
  'lesson': 'White has a king on e4 and a passed d-pawn on d4. Black’s king on f6 is close enough to '
            'challenge the pawn, so an immediate pawn push is not the plan. White must first improve the '
            'king. The key is 1.Kd5!: the king steps in front of its pawn and takes away important central '
            'squares. This is shouldering: White’s king occupies the route Black would like to use and '
            'forces the defender onto a less useful path. After the king reaches c6, the kings stand in '
            'direct opposition on the sixth rank. White has the opposition, and the pawn advance d5+ uses '
            'check to gain the tempo needed to continue. The king leads; the pawn follows.',
  'task': 'Find the king move that makes progress without pushing the pawn too early. During the '
          'walkthrough, identify (1) the squares controlled by the shoulder, (2) the moment direct '
          'opposition is established, and (3) why d5+ is the right time to advance.',
  'strategic_idea': 'Shouldering restricts the enemy king’s route; opposition controls who must give way. '
                    'Use the king to win access first, then advance the pawn with tempo.',
  'best_move_summary': '1.Kd5! — put the king in front of the pawn and shoulder Black away from the central '
                       'route. Do not start with 1.d5?; the king must secure the route first.',
  'opponent_responses_and_alternatives': 'The principal defensive route in the model line is 1...Ke7, '
                                         'keeping the king near the centre. White answers 2.Kc6, '
                                         'establishing direct opposition. A second illustrative route is '
                                         '1...Kf7; White still advances to c6 and uses the same '
                                         'opposition-and-check idea. Both lines are winning for White; the '
                                         'second route simply takes one or two moves longer to reach the '
                                         'same pawn promotion.',
  'conclusion': 'The order matters: king activity first, shoulder the defender away, establish opposition, '
                'and only then push the pawn. A pawn advance is strongest when it gains a tempo or is '
                'protected by the king’s position.',
  'sample_answer': 'White wins the race to promotion by playing 1.Kd5!. The king moves in front of the '
                   'd-pawn and restricts Black’s central route. After ...Ke7, 2.Kc6 places the kings in '
                   'direct opposition. The pawn advance 3.d5+ checks the black king and gains the tempo '
                   'needed for d6, d7 and d8=Q.',
  'sample_explanation': 'The first move is a king move, not a pawn move. Kd5 is the shoulder: it controls e6 '
                        'and e5 and makes it harder for Black to approach the pawn from the front. Kc6 then '
                        'establishes direct opposition against a king on e6. The checking pawn advance '
                        'forces the defender to move again, allowing the pawn to reach the eighth rank.',
  'board_cues': {'highlights': {'e4': 'cue-king',
                                'd4': 'cue-target',
                                'f6': 'cue-enemy',
                                'd5': 'cue-key',
                                'e6': 'cue-zone'},
                 'arrows': [{'from': 'e4', 'to': 'd5', 'color': '#16834a'}]},
  'solution_intro': 'Watch the sequence: shoulder first, establish opposition next, and advance the pawn '
                    'only when the checking move gains a tempo.',
  'solution_steps': [{'san': 'Kd5',
                      'purpose': 'Shoulder the defending king away from the central route.',
                      'explanation': 'White’s king steps from e4 to d5, in front of the d-pawn. From d5 it '
                                     'controls e6 and e5, two important squares on Black’s most direct route '
                                     'toward the pawn. The pawn stays on d4 for now: king activity comes '
                                     'first.',
                      'highlights': {'d5': 'cue-key', 'd4': 'cue-target', 'e6': 'cue-zone', 'e5': 'cue-zone'},
                      'arrows': [{'from': 'e4', 'to': 'd5', 'color': '#16834a'}]},
                     {'san': 'Ke7',
                      'purpose': 'Black chooses the central defensive route.',
                      'explanation': 'Black moves toward e7, trying to remain close to the pawn’s queening '
                                     'file. White’s shoulder has already taken away the most direct central '
                                     'entry squares, so Black must approach from a less convenient angle.',
                      'highlights': {'e7': 'cue-enemy', 'd5': 'cue-key'},
                      'arrows': [{'from': 'f6', 'to': 'e7', 'color': '#c2410c'}]},
                     {'san': 'Kc6',
                      'purpose': 'Advance the king and establish direct opposition.',
                      'explanation': 'White moves from d5 to c6. The kings now stand on c6 and e7; White is '
                                     'ready to meet a king on e6 with direct opposition across d6. The king '
                                     'remains ahead of the pawn, keeping the route clear.',
                      'highlights': {'c6': 'cue-key', 'e7': 'cue-enemy', 'd6': 'cue-zone'},
                      'arrows': [{'from': 'd5', 'to': 'c6', 'color': '#16834a'}]},
                     {'san': 'Ke6',
                      'purpose': 'Black steps into the opposition.',
                      'explanation': 'Black moves from e7 to e6. The kings now face each other on the sixth '
                                     'rank with d6 between them. White has the opposition because Black has '
                                     'just moved; the defender must now respond to White’s next move.',
                      'highlights': {'c6': 'cue-key', 'e6': 'cue-enemy', 'd6': 'cue-zone'},
                      'arrows': [{'from': 'e7', 'to': 'e6', 'color': '#c2410c'}]},
                     {'san': 'd5+',
                      'purpose': 'Use the pawn advance to gain a tempo with check.',
                      'explanation': 'White advances the pawn from d4 to d5. This is not a routine push: the '
                                     'pawn on d5 attacks e6, so Black is in check and must move. The king’s '
                                     'earlier work makes this checking advance possible without allowing '
                                     'Black to stop the pawn.',
                      'highlights': {'d5': 'cue-target', 'e6': 'cue-warn', 'c6': 'cue-key'},
                      'arrows': [{'from': 'd4', 'to': 'd5', 'color': '#16834a'}]},
                     {'san': 'Ke5',
                      'purpose': 'Black leaves the pawn’s checking attack.',
                      'explanation': 'Black moves from e6 to e5 to escape the pawn check. The black king is '
                                     'now farther from the d-file, while White’s king remains on c6 '
                                     'supporting the pawn’s route.',
                      'highlights': {'e5': 'cue-enemy', 'd5': 'cue-target', 'c6': 'cue-key'},
                      'arrows': [{'from': 'e6', 'to': 'e5', 'color': '#c2410c'}]},
                     {'san': 'd6',
                      'purpose': 'Advance while the defending king is displaced.',
                      'explanation': 'The pawn advances from d5 to d6. Black’s king cannot capture it: d6 is '
                                     'protected by the white king on c6. The pawn is now one step closer to '
                                     'promotion, and the king continues to support it.',
                      'highlights': {'d6': 'cue-target', 'c6': 'cue-key', 'e5': 'cue-enemy'},
                      'arrows': [{'from': 'd5', 'to': 'd6', 'color': '#16834a'}]},
                     {'san': 'Ke4',
                      'purpose': 'Black tries to approach the pawn from the side.',
                      'explanation': 'Black moves from e5 to e4, attempting to get closer to the d-pawn. '
                                     'White’s king still protects d6 and controls the squares the black king '
                                     'would need to occupy to capture the pawn.',
                      'highlights': {'e4': 'cue-enemy', 'd6': 'cue-target', 'c6': 'cue-key'},
                      'arrows': [{'from': 'e5', 'to': 'e4', 'color': '#c2410c'}]},
                     {'san': 'd7',
                      'purpose': 'Bring the pawn to the seventh rank.',
                      'explanation': 'White advances from d6 to d7. The pawn is protected by the king on c6. '
                                     'Black’s king is too far away to capture it or occupy d8 before '
                                     'promotion.',
                      'highlights': {'d7': 'cue-target', 'c6': 'cue-key', 'e4': 'cue-enemy'},
                      'arrows': [{'from': 'd6', 'to': 'd7', 'color': '#16834a'}]},
                     {'san': 'Kf5',
                      'purpose': 'Black makes a final attempt to approach.',
                      'explanation': 'Black moves from e4 to f5, but this does not stop the pawn. The white '
                                     'king still guards d7, and Black cannot reach the promotion square in '
                                     'time.',
                      'highlights': {'f5': 'cue-enemy', 'd7': 'cue-target', 'c6': 'cue-key'},
                      'arrows': [{'from': 'e4', 'to': 'f5', 'color': '#c2410c'}]},
                     {'san': 'd8=Q',
                      'purpose': 'Promote the passed pawn.',
                      'explanation': 'The pawn reaches d8 and promotes to a queen. The complete line '
                                     'demonstrates the intended technique: the king first restricts the '
                                     'defender, opposition makes the defender yield, and the pawn advances '
                                     'only after the route has been secured.',
                      'highlights': {'d8': 'cue-key', 'f5': 'cue-enemy'},
                      'arrows': [{'from': 'd7', 'to': 'd8', 'color': '#16834a'}]}],
  'solution_variations': [{'id': 'main',
                           'label': 'Main line — 1...Ke7',
                           'intro': 'Main defensive route: Black stays central. Follow how White’s shoulder '
                                    'and opposition make the checking pawn advance possible.',
                           'steps': [{'san': 'Kd5',
                                      'purpose': 'Shoulder the defending king away from the central route.',
                                      'explanation': 'White’s king steps from e4 to d5, in front of the '
                                                     'd-pawn. From d5 it controls e6 and e5, two important '
                                                     'squares on Black’s most direct route toward the pawn. '
                                                     'The pawn stays on d4 for now: king activity comes '
                                                     'first.',
                                      'highlights': {'d5': 'cue-key',
                                                     'd4': 'cue-target',
                                                     'e6': 'cue-zone',
                                                     'e5': 'cue-zone'},
                                      'arrows': [{'from': 'e4', 'to': 'd5', 'color': '#16834a'}]},
                                     {'san': 'Ke7',
                                      'purpose': 'Black chooses the central defensive route.',
                                      'explanation': 'Black moves toward e7, trying to remain close to the '
                                                     'pawn’s queening file. White’s shoulder has already '
                                                     'taken away the most direct central entry squares, so '
                                                     'Black must approach from a less convenient angle.',
                                      'highlights': {'e7': 'cue-enemy', 'd5': 'cue-key'},
                                      'arrows': [{'from': 'f6', 'to': 'e7', 'color': '#c2410c'}]},
                                     {'san': 'Kc6',
                                      'purpose': 'Advance the king and establish direct opposition.',
                                      'explanation': 'White moves from d5 to c6. The kings now stand on c6 '
                                                     'and e7; White is ready to meet a king on e6 with '
                                                     'direct opposition across d6. The king remains ahead of '
                                                     'the pawn, keeping the route clear.',
                                      'highlights': {'c6': 'cue-key', 'e7': 'cue-enemy', 'd6': 'cue-zone'},
                                      'arrows': [{'from': 'd5', 'to': 'c6', 'color': '#16834a'}]},
                                     {'san': 'Ke6',
                                      'purpose': 'Black steps into the opposition.',
                                      'explanation': 'Black moves from e7 to e6. The kings now face each '
                                                     'other on the sixth rank with d6 between them. White '
                                                     'has the opposition because Black has just moved; the '
                                                     'defender must now respond to White’s next move.',
                                      'highlights': {'c6': 'cue-key', 'e6': 'cue-enemy', 'd6': 'cue-zone'},
                                      'arrows': [{'from': 'e7', 'to': 'e6', 'color': '#c2410c'}]},
                                     {'san': 'd5+',
                                      'purpose': 'Use the pawn advance to gain a tempo with check.',
                                      'explanation': 'White advances the pawn from d4 to d5. This is not a '
                                                     'routine push: the pawn on d5 attacks e6, so Black is '
                                                     'in check and must move. The king’s earlier work makes '
                                                     'this checking advance possible without allowing Black '
                                                     'to stop the pawn.',
                                      'highlights': {'d5': 'cue-target', 'e6': 'cue-warn', 'c6': 'cue-key'},
                                      'arrows': [{'from': 'd4', 'to': 'd5', 'color': '#16834a'}]},
                                     {'san': 'Ke5',
                                      'purpose': 'Black leaves the pawn’s checking attack.',
                                      'explanation': 'Black moves from e6 to e5 to escape the pawn check. '
                                                     'The black king is now farther from the d-file, while '
                                                     'White’s king remains on c6 supporting the pawn’s '
                                                     'route.',
                                      'highlights': {'e5': 'cue-enemy', 'd5': 'cue-target', 'c6': 'cue-key'},
                                      'arrows': [{'from': 'e6', 'to': 'e5', 'color': '#c2410c'}]},
                                     {'san': 'd6',
                                      'purpose': 'Advance while the defending king is displaced.',
                                      'explanation': 'The pawn advances from d5 to d6. Black’s king cannot '
                                                     'capture it: d6 is protected by the white king on c6. '
                                                     'The pawn is now one step closer to promotion, and the '
                                                     'king continues to support it.',
                                      'highlights': {'d6': 'cue-target', 'c6': 'cue-key', 'e5': 'cue-enemy'},
                                      'arrows': [{'from': 'd5', 'to': 'd6', 'color': '#16834a'}]},
                                     {'san': 'Ke4',
                                      'purpose': 'Black tries to approach the pawn from the side.',
                                      'explanation': 'Black moves from e5 to e4, attempting to get closer to '
                                                     'the d-pawn. White’s king still protects d6 and '
                                                     'controls the squares the black king would need to '
                                                     'occupy to capture the pawn.',
                                      'highlights': {'e4': 'cue-enemy', 'd6': 'cue-target', 'c6': 'cue-key'},
                                      'arrows': [{'from': 'e5', 'to': 'e4', 'color': '#c2410c'}]},
                                     {'san': 'd7',
                                      'purpose': 'Bring the pawn to the seventh rank.',
                                      'explanation': 'White advances from d6 to d7. The pawn is protected by '
                                                     'the king on c6. Black’s king is too far away to '
                                                     'capture it or occupy d8 before promotion.',
                                      'highlights': {'d7': 'cue-target', 'c6': 'cue-key', 'e4': 'cue-enemy'},
                                      'arrows': [{'from': 'd6', 'to': 'd7', 'color': '#16834a'}]},
                                     {'san': 'Kf5',
                                      'purpose': 'Black makes a final attempt to approach.',
                                      'explanation': 'Black moves from e4 to f5, but this does not stop the '
                                                     'pawn. The white king still guards d7, and Black cannot '
                                                     'reach the promotion square in time.',
                                      'highlights': {'f5': 'cue-enemy', 'd7': 'cue-target', 'c6': 'cue-key'},
                                      'arrows': [{'from': 'e4', 'to': 'f5', 'color': '#c2410c'}]},
                                     {'san': 'd8=Q',
                                      'purpose': 'Promote the passed pawn.',
                                      'explanation': 'The pawn reaches d8 and promotes to a queen. The '
                                                     'complete line demonstrates the intended technique: the '
                                                     'king first restricts the defender, opposition makes '
                                                     'the defender yield, and the pawn advances only after '
                                                     'the route has been secured.',
                                      'highlights': {'d8': 'cue-key', 'f5': 'cue-enemy'},
                                      'arrows': [{'from': 'd7', 'to': 'd8', 'color': '#16834a'}]}]},
                          {'id': 'alternate',
                           'label': 'Alternative — 1...Kf7',
                           'intro': 'Alternative king route: Black steps toward f7. White still uses Kc6 to '
                                    'establish the opposition idea, then gains a tempo with d5+.',
                           'steps': [{'san': 'Kd5',
                                      'purpose': 'Shoulder the defending king away from the central route.',
                                      'explanation': 'White’s king steps in front of the pawn and controls '
                                                     'e6 and e5. The pawn remains on d4 until the king has '
                                                     'improved its position.',
                                      'highlights': {'d5': 'cue-key', 'e6': 'cue-zone', 'e5': 'cue-zone'},
                                      'arrows': [{'from': 'e4', 'to': 'd5', 'color': '#16834a'}]},
                                     {'san': 'Kf7',
                                      'purpose': 'Black chooses a different king route.',
                                      'explanation': 'Black moves from f6 to f7. This is an alternative '
                                                     'attempt to approach the pawn from the kingside rather '
                                                     'than stepping toward e7.',
                                      'highlights': {'f7': 'cue-enemy', 'd5': 'cue-key'},
                                      'arrows': [{'from': 'f6', 'to': 'f7', 'color': '#c2410c'}]},
                                     {'san': 'Kc6',
                                      'purpose': 'White keeps the king in front and prepares opposition.',
                                      'explanation': 'White advances to c6. The king continues to restrict '
                                                     'Black’s access to the d-file and supports the pawn’s '
                                                     'advance.',
                                      'highlights': {'c6': 'cue-key', 'f7': 'cue-enemy', 'd6': 'cue-zone'},
                                      'arrows': [{'from': 'd5', 'to': 'c6', 'color': '#16834a'}]},
                                     {'san': 'Ke6',
                                      'purpose': 'Black approaches the central opposition square.',
                                      'explanation': 'Black moves from f7 to e6. The kings are now separated '
                                                     'by d6 on the sixth rank. White has the opposition, and '
                                                     'the pawn can advance with check.',
                                      'highlights': {'c6': 'cue-key', 'e6': 'cue-enemy', 'd6': 'cue-zone'},
                                      'arrows': [{'from': 'f7', 'to': 'e6', 'color': '#c2410c'}]},
                                     {'san': 'd5+',
                                      'purpose': 'Force the black king to move with check.',
                                      'explanation': 'The pawn advances to d5 and checks the king on e6. '
                                                     'This gains a tempo and prevents Black from simply '
                                                     'holding its position in front of the pawn.',
                                      'highlights': {'d5': 'cue-target', 'e6': 'cue-warn'},
                                      'arrows': [{'from': 'd4', 'to': 'd5', 'color': '#16834a'}]},
                                     {'san': 'Ke5',
                                      'purpose': 'Black escapes the pawn check.',
                                      'explanation': 'Black steps to e5. White’s king remains on c6, '
                                                     'protecting the pawn’s route and keeping Black away '
                                                     'from d6.',
                                      'highlights': {'e5': 'cue-enemy', 'c6': 'cue-key'},
                                      'arrows': [{'from': 'e6', 'to': 'e5', 'color': '#c2410c'}]},
                                     {'san': 'd6',
                                      'purpose': 'Advance the pawn under the king’s protection.',
                                      'explanation': 'White moves the pawn to d6. The king on c6 protects '
                                                     'it, so Black cannot capture it.',
                                      'highlights': {'d6': 'cue-target', 'c6': 'cue-key'},
                                      'arrows': [{'from': 'd5', 'to': 'd6', 'color': '#16834a'}]},
                                     {'san': 'Ke4',
                                      'purpose': 'Black approaches from the side.',
                                      'explanation': 'Black moves to e4, but the white king continues to '
                                                     'protect the pawn and control the key approach squares.',
                                      'highlights': {'e4': 'cue-enemy', 'd6': 'cue-target', 'c6': 'cue-key'},
                                      'arrows': [{'from': 'e5', 'to': 'e4', 'color': '#c2410c'}]},
                                     {'san': 'd7',
                                      'purpose': 'Advance to the seventh rank.',
                                      'explanation': 'The pawn reaches d7, protected by the white king. '
                                                     'Black cannot prevent promotion.',
                                      'highlights': {'d7': 'cue-target', 'c6': 'cue-key'},
                                      'arrows': [{'from': 'd6', 'to': 'd7', 'color': '#16834a'}]},
                                     {'san': 'Kf5',
                                      'purpose': 'Black tries one final approach.',
                                      'explanation': 'Black moves to f5, but it is too late to stop the '
                                                     'pawn.',
                                      'highlights': {'f5': 'cue-enemy', 'd7': 'cue-target'},
                                      'arrows': [{'from': 'e4', 'to': 'f5', 'color': '#c2410c'}]},
                                     {'san': 'd8=Q',
                                      'purpose': 'Promote the pawn.',
                                      'explanation': 'White promotes on d8. This branch illustrates the same '
                                                     'strategic plan against a different first king route.',
                                      'highlights': {'d8': 'cue-key'},
                                      'arrows': [{'from': 'd7', 'to': 'd8', 'color': '#16834a'}]}]}],
  'required_first_move': 'Kd5'},
 {'id': 2,
  'module': 'King and Pawn Endgames',
  'title': 'The Square Rule',
  'level': 'Beginner',
  'player': 'w',
  'fen': '8/8/8/P3k3/8/8/8/7K w - - 0 1',
  'required_first_move': 'a6',
  'objective': 'Use the square rule to decide whether a passed pawn can promote before the defending king '
               'catches it.',
  'lesson': 'White has a passed pawn on a5, White’s king is far away on h1, and Black’s king is on e5. The '
            'pawn needs three moves to reach a8. The square of a pawn on a5 is a5–d8; Black’s king on e5 is '
            'just outside it. White should not waste a tempo moving the distant king: push the pawn '
            'immediately. After 1.a6, the pawn needs only two moves and the new square is a6–c8. Black’s '
            'king cannot reach it in time.',
  'task': 'Before moving, identify the pawn’s promotion square and construct its square. Decide whether the '
          'black king can enter that square in time. Then play the pawn race to promotion.',
  'strategic_idea': 'The square rule is a fast way to judge an unsupported passed pawn. Imagine a square '
                    'whose side runs from the pawn’s current rank to its queening square. If the defending '
                    'king is outside and cannot move into the square in time, the pawn promotes. Each pawn '
                    'advance shrinks the square.',
  'best_move_summary': '1.a6! — advance immediately. The black king on e5 is outside the pawn’s square, and '
                       'the pawn must not lose a tempo.',
  'opponent_responses_and_alternatives': 'Black’s most direct attempts are to approach via d6 or d5. Both '
                                         'routes fail to catch the pawn: after 1.a6, the relevant square is '
                                         'a6–c8, and Black’s king remains outside it. Both defences fail for '
                                         'the same reason: the black king is outside the square of the pawn, '
                                         'so the pawn keeps advancing.',
  'conclusion': 'Count the pawn’s moves to promotion and compare that with the king’s distance to the '
                'square. If the king is outside and cannot enter in time, push the pawn without delay. '
                'Recalculate the smaller square after every pawn move.',
  'sample_answer': 'White should play 1.a6! The pawn on a5 needs three moves to promote, while the black '
                   'king on e5 is outside the square a5–d8. After 1.a6, the pawn needs only two moves and '
                   'the relevant square shrinks to a6–c8. Whether Black tries 1...Kd6 or 1...Kd5, the king '
                   'cannot reach the pawn before 2.a7 and 3.a8=Q.',
  'sample_explanation': 'The square rule is a counting method, not a guess based on which king looks close. '
                        'Draw the square from the pawn to its queening square. Black begins outside it. '
                        'After the pawn advances, redraw the smaller square; the king still cannot enter in '
                        'time. The white king on h1 is deliberately too far away to influence the race, so '
                        'this isolates the rule.',
  'board_cues': {'highlights': {'a5': 'cue-target', 'e5': 'cue-enemy', 'a8': 'cue-zone', 'd8': 'cue-zone'},
                 'arrows': [{'from': 'a5', 'to': 'a6', 'color': '#16834a'}]},
  'solution_intro': 'Follow the pawn’s square. Notice how it shrinks after each advance, while the black '
                    'king remains outside and cannot catch the runner.',
  'solution_steps': [{'san': 'a6',
                      'purpose': 'Advance immediately: the black king is outside the pawn’s square.',
                      'explanation': 'White pushes from a5 to a6. The promotion square is a8 and the pawn '
                                     'now needs only two more moves. The square for a pawn on a6 reaches c8; '
                                     'Black’s king on e5 is outside it. The key is to count the pawn’s '
                                     'remaining moves, not just the distance between the kings.',
                      'highlights': {'a5': 'cue-target',
                                     'a6': 'cue-key',
                                     'e5': 'cue-enemy',
                                     'c8': 'cue-zone'},
                      'arrows': [{'from': 'a5', 'to': 'a6', 'color': '#16834a'}]},
                     {'san': 'Kd6',
                      'purpose': 'Black takes the most direct route toward the pawn’s square.',
                      'explanation': 'Black heads from e5 to d6, trying to enter the pawn’s promotion '
                                     'square. But after 1.a6 the relevant square is a6–c8, and d6 is still '
                                     'outside it. White has two pawn moves left; Black cannot reach the pawn '
                                     'in time.',
                      'highlights': {'d6': 'cue-enemy', 'a6': 'cue-target', 'c8': 'cue-zone'},
                      'arrows': [{'from': 'e5', 'to': 'd6', 'color': '#c2410c'}]},
                     {'san': 'a7',
                      'purpose': 'The pawn advances; the defender is now too far away.',
                      'explanation': 'White moves from a6 to a7. The pawn is one step from promotion. '
                                     'Black’s king on d6 is three files away and cannot reach a8 or capture '
                                     'the pawn before it promotes.',
                      'highlights': {'a7': 'cue-key', 'd6': 'cue-enemy', 'a8': 'cue-zone'},
                      'arrows': [{'from': 'a6', 'to': 'a7', 'color': '#16834a'}]},
                     {'san': 'Kc7',
                      'purpose': 'Black makes its final approach.',
                      'explanation': 'Black moves from d6 to c7, the closest practical approach to the '
                                     'queening square. It is still two files from the pawn on a7, and it '
                                     'cannot capture it on the next move.',
                      'highlights': {'c7': 'cue-enemy', 'a7': 'cue-target', 'a8': 'cue-zone'},
                      'arrows': [{'from': 'd6', 'to': 'c7', 'color': '#c2410c'}]},
                     {'san': 'a8=Q',
                      'purpose': 'Promote: the square rule has correctly predicted the race.',
                      'explanation': 'White advances from a7 to a8 and promotes to a queen. Black’s king '
                                     'could not enter the pawn’s square in time. This is the square rule in '
                                     'action: when the defending king starts outside the square and has no '
                                     'special tempo or blocking resource, the pawn promotes.',
                      'highlights': {'a8': 'cue-key', 'c7': 'cue-enemy'},
                      'arrows': [{'from': 'a7', 'to': 'a8', 'color': '#16834a'}]}],
  'solution_variations': [{'id': 'main',
                           'label': 'Main line — 1...Kd6',
                           'intro': 'Black takes the direct route toward the pawn. Track the updated square '
                                    'after 1.a6.',
                           'steps': [{'san': 'a6',
                                      'purpose': 'Advance immediately: the black king is outside the pawn’s '
                                                 'square.',
                                      'explanation': 'White pushes from a5 to a6. The promotion square is a8 '
                                                     'and the pawn now needs only two more moves. The square '
                                                     'for a pawn on a6 reaches c8; Black’s king on e5 is '
                                                     'outside it. The key is to count the pawn’s remaining '
                                                     'moves, not just the distance between the kings.',
                                      'highlights': {'a5': 'cue-target',
                                                     'a6': 'cue-key',
                                                     'e5': 'cue-enemy',
                                                     'c8': 'cue-zone'},
                                      'arrows': [{'from': 'a5', 'to': 'a6', 'color': '#16834a'}]},
                                     {'san': 'Kd6',
                                      'purpose': 'Black takes the most direct route toward the pawn’s '
                                                 'square.',
                                      'explanation': 'Black heads from e5 to d6, trying to enter the pawn’s '
                                                     'promotion square. But after 1.a6 the relevant square '
                                                     'is a6–c8, and d6 is still outside it. White has two '
                                                     'pawn moves left; Black cannot reach the pawn in time.',
                                      'highlights': {'d6': 'cue-enemy', 'a6': 'cue-target', 'c8': 'cue-zone'},
                                      'arrows': [{'from': 'e5', 'to': 'd6', 'color': '#c2410c'}]},
                                     {'san': 'a7',
                                      'purpose': 'The pawn advances; the defender is now too far away.',
                                      'explanation': 'White moves from a6 to a7. The pawn is one step from '
                                                     'promotion. Black’s king on d6 is three files away and '
                                                     'cannot reach a8 or capture the pawn before it '
                                                     'promotes.',
                                      'highlights': {'a7': 'cue-key', 'd6': 'cue-enemy', 'a8': 'cue-zone'},
                                      'arrows': [{'from': 'a6', 'to': 'a7', 'color': '#16834a'}]},
                                     {'san': 'Kc7',
                                      'purpose': 'Black makes its final approach.',
                                      'explanation': 'Black moves from d6 to c7, the closest practical '
                                                     'approach to the queening square. It is still two files '
                                                     'from the pawn on a7, and it cannot capture it on the '
                                                     'next move.',
                                      'highlights': {'c7': 'cue-enemy', 'a7': 'cue-target', 'a8': 'cue-zone'},
                                      'arrows': [{'from': 'd6', 'to': 'c7', 'color': '#c2410c'}]},
                                     {'san': 'a8=Q',
                                      'purpose': 'Promote: the square rule has correctly predicted the race.',
                                      'explanation': 'White advances from a7 to a8 and promotes to a queen. '
                                                     'Black’s king could not enter the pawn’s square in '
                                                     'time. This is the square rule in action: when the '
                                                     'defending king starts outside the square and has no '
                                                     'special tempo or blocking resource, the pawn promotes.',
                                      'highlights': {'a8': 'cue-key', 'c7': 'cue-enemy'},
                                      'arrows': [{'from': 'a7', 'to': 'a8', 'color': '#16834a'}]}]},
                          {'id': 'alternate',
                           'label': 'Alternative — 1...Kd5',
                           'intro': 'Black approaches by the other central route. White must keep the pawn '
                                    'moving.',
                           'steps': [{'san': 'a6',
                                      'purpose': 'Advance the passed pawn at once.',
                                      'explanation': 'White starts the race with 1.a6. The pawn has two '
                                                     'moves left to promote, while Black’s king starts '
                                                     'outside the updated square.',
                                      'highlights': {'a5': 'cue-target', 'a6': 'cue-key', 'e5': 'cue-enemy'},
                                      'arrows': [{'from': 'a5', 'to': 'a6', 'color': '#16834a'}]},
                                     {'san': 'Kd5',
                                      'purpose': 'Black approaches from the other central square.',
                                      'explanation': 'Black chooses 1...Kd5 instead of ...Kd6. This also '
                                                     'aims toward the queening route, but the king remains '
                                                     'outside the square a6–c8. White must keep advancing '
                                                     'without wasting a tempo.',
                                      'highlights': {'d5': 'cue-enemy', 'a6': 'cue-target', 'c8': 'cue-zone'},
                                      'arrows': [{'from': 'e5', 'to': 'd5', 'color': '#c2410c'}]},
                                     {'san': 'a7',
                                      'purpose': 'Keep the pawn moving.',
                                      'explanation': 'White advances to a7. The pawn is now one move from '
                                                     'promotion. Black’s king is still too far away to reach '
                                                     'the promotion square or capture the pawn.',
                                      'highlights': {'a7': 'cue-key', 'd5': 'cue-enemy', 'a8': 'cue-zone'},
                                      'arrows': [{'from': 'a6', 'to': 'a7', 'color': '#16834a'}]},
                                     {'san': 'Kc6',
                                      'purpose': 'Black tries to get closer to the queening square.',
                                      'explanation': 'Black moves to c6, the closest approach along this '
                                                     'route. The king is still unable to stop the pawn’s '
                                                     'next move.',
                                      'highlights': {'c6': 'cue-enemy', 'a7': 'cue-target', 'a8': 'cue-zone'},
                                      'arrows': [{'from': 'd5', 'to': 'c6', 'color': '#c2410c'}]},
                                     {'san': 'a8=Q+',
                                      'purpose': 'Promote with check.',
                                      'explanation': 'White promotes on a8. The new queen checks the black '
                                                     'king on c6 along the diagonal a8–b7–c6. The checking '
                                                     'promotion makes the failure of the chase especially '
                                                     'clear: Black has not reached the pawn in time.',
                                      'highlights': {'a8': 'cue-key', 'c6': 'cue-warn'},
                                      'arrows': [{'from': 'a7', 'to': 'a8', 'color': '#16834a'}]}]}]},
 {'id': 3,
  'module': 'King and Pawn Endgames',
  'title': 'Outside Passed Pawn',
  'level': 'Intermediate',
  'player': 'w',
  'fen': '8/8/4k3/6p1/P5P1/4K3/8/8 w - - 0 1',
  'objective': 'Use an outside passed pawn as a decoy: either force the defending king away from the other '
               'wing or promote if it refuses to chase.',
  'lesson': 'An outside passed pawn is far from the main group of pawns. Its value is not only the chance to '
            'promote: it can pull the enemy king away from another target. In this position White has a '
            'passed a-pawn on the queenside, a king on e3, and a pawn on g4. Black has a king on e6 and a '
            'pawn on g5. White advances 1.a5!. If Black chases the passer, White’s king enters on the '
            'kingside and wins g5. If Black stays near the kingside, the a-pawn advances to a8 and promotes. '
            'The pawn is a decoy: Black cannot guard both wings with one king.',
  'task': 'Play 1.a5!. Follow the main line where Black chases and captures the a-pawn, then see how White’s '
          'king wins the g5-pawn. Choose the alternative line to see what happens when Black stays near the '
          'kingside instead.',
  'strategic_idea': 'The outside passer creates a two-front problem. If the defending king chases it, your '
                    'king attacks the pawns on the opposite wing; if the defender refuses to chase, the '
                    'passer advances and promotes.',
  'best_move_summary': '1.a5! — use the outside passed pawn as a decoy. Do not judge it only by whether it '
                       'survives: its job is to draw the black king away from g5.',
  'opponent_responses_and_alternatives': 'Black’s most direct practical defence is to chase the a-pawn with '
                                         '...Kd6, ...Kc6 and ...Kb7. After White activates the king with '
                                         'Ke4, Black can capture the passer, but White reaches g5 and wins '
                                         'the kingside pawn. If Black instead plays ...Kf6 and remains near '
                                         'the kingside, White advances a6, a7 and a8=Q before the king can '
                                         'catch the pawn. The timing is the key point: each king move Black '
                                         'makes gives White one tempo to advance the outside passer or win '
                                         'the kingside pawn.',
  'conclusion': 'An outside passed pawn can win even when it is captured. It forces the defender to choose '
                'between two distant tasks. Use the time spent chasing the passer to invade with your king '
                'on the other wing.',
  'sample_answer': '1.a5! is the key. If Black chases with 1...Kd6, White advances the pawn to a7, then '
                   'activates the king with Ke4. After ...Kxa7, White plays Kf5 and Kxg5, winning the black '
                   'pawn. If Black does not chase, the a-pawn promotes.',
  'sample_explanation': 'The a-pawn is a decoy. Black’s king cannot both capture it and protect the g5-pawn. '
                        'White uses the tempi gained by the chase to bring the king from e3 to e4, f5 and '
                        'g5. If Black stays near the kingside, the a-pawn reaches a8 before the king can '
                        'catch it.',
  'board_cues': {'highlights': {'a4': 'cue-target',
                                'a5': 'cue-key',
                                'e6': 'cue-enemy',
                                'g5': 'cue-zone',
                                'g4': 'cue-target'},
                 'arrows': [{'from': 'a4', 'to': 'a5', 'color': '#16834a'}]},
  'solution_steps': [{'san': 'a5',
                      'purpose': 'Advance the outside passer and force Black to choose between chasing it '
                                 'and guarding the kingside.',
                      'explanation': 'The a-pawn is far from the g-file pawn group. It is an outside passed '
                                     'pawn: Black’s king must travel a long way to stop it. White uses the '
                                     'pawn as a decoy, not simply as a race to promotion.',
                      'highlights': {'a4': 'cue-target', 'a5': 'cue-key', 'e6': 'cue-enemy'},
                      'arrows': [{'from': 'a4', 'to': 'a5', 'color': '#16834a'}]},
                     {'san': 'Kd6',
                      'purpose': 'Black takes the direct route towards the outside passer.',
                      'explanation': 'The black king leaves the kingside and heads for the a-pawn. This is '
                                     'the critical concession: while Black spends tempi chasing the passer, '
                                     'White’s king will enter the kingside and attack the g5-pawn.',
                      'highlights': {'d6': 'cue-enemy', 'a5': 'cue-target', 'g5': 'cue-zone'},
                      'arrows': [{'from': 'e6', 'to': 'd6', 'color': '#c2410c'}]},
                     {'san': 'a6',
                      'purpose': 'Keep the passer moving and make Black continue the chase.',
                      'explanation': 'The pawn advances from a5 to a6. Black cannot pause to return to the '
                                     'kingside: if the pawn is ignored, it will reach a7 and then promote.',
                      'highlights': {'a6': 'cue-key', 'd6': 'cue-enemy'},
                      'arrows': [{'from': 'a5', 'to': 'a6', 'color': '#16834a'}]},
                     {'san': 'Kc6',
                      'purpose': 'Continue towards the pawn rather than abandon the queenside.',
                      'explanation': 'Black moves from d6 to c6. The king is still committed to stopping the '
                                     'outside passer, while White’s king remains ready to approach the '
                                     'g5-pawn.',
                      'highlights': {'c6': 'cue-enemy', 'a6': 'cue-target'},
                      'arrows': [{'from': 'd6', 'to': 'c6', 'color': '#c2410c'}]},
                     {'san': 'a7',
                      'purpose': 'Create the immediate threat of promotion.',
                      'explanation': 'The pawn reaches a7 and threatens a8=Q. Black must deal with it now; '
                                     'the outside pawn has done its job by pulling the defending king far '
                                     'away from the other wing.',
                      'highlights': {'a7': 'cue-key', 'a8': 'cue-zone', 'c6': 'cue-enemy'},
                      'arrows': [{'from': 'a6', 'to': 'a7', 'color': '#16834a'}]},
                     {'san': 'Kb7',
                      'purpose': 'Reach the queening square in time to capture the pawn.',
                      'explanation': 'Black moves from c6 to b7. The king is now adjacent to a7 and can '
                                     'capture the pawn next move. This is the point of the decoy: Black can '
                                     'take the passer, but the king has been drawn away from the kingside.',
                      'highlights': {'b7': 'cue-enemy', 'a7': 'cue-target'},
                      'arrows': [{'from': 'c6', 'to': 'b7', 'color': '#c2410c'}]},
                     {'san': 'Ke4',
                      'purpose': 'Activate the king while Black is occupied with the a-pawn.',
                      'explanation': 'White moves the king from e3 to e4, beginning the route towards g5. '
                                     'The a-pawn still forces Black’s next move. White’s king is now ready '
                                     'to approach the black pawn on g5.',
                      'highlights': {'e4': 'cue-key', 'g5': 'cue-target', 'a7': 'cue-zone'},
                      'arrows': [{'from': 'e3', 'to': 'e4', 'color': '#16834a'}]},
                     {'san': 'Kxa7',
                      'purpose': 'Capture the decoy pawn; this is Black’s practical task.',
                      'explanation': 'Black takes the a7-pawn. The pawn does not need to promote to be '
                                     'successful: it has drawn the black king from e6 all the way to a7, '
                                     'leaving the g5-pawn undefended against White’s king.',
                      'highlights': {'a7': 'cue-enemy', 'g5': 'cue-target'},
                      'arrows': [{'from': 'b7', 'to': 'a7', 'color': '#c2410c'}]},
                     {'san': 'Kf5',
                      'purpose': 'Approach the kingside target with tempo.',
                      'explanation': 'White’s king moves from e4 to f5. It is now one step from capturing '
                                     'the black pawn on g5. Black’s king is on a7 and cannot return in time '
                                     'to protect it.',
                      'highlights': {'f5': 'cue-key', 'g5': 'cue-target', 'a7': 'cue-enemy'},
                      'arrows': [{'from': 'e4', 'to': 'f5', 'color': '#16834a'}]},
                     {'san': 'Kb6',
                      'purpose': 'Black tries to return, but the kingside pawn is already lost.',
                      'explanation': 'Black moves from a7 to b6, beginning the long journey back. This '
                                     'cannot prevent White from taking g5 on the next move.',
                      'highlights': {'b6': 'cue-enemy', 'g5': 'cue-target'},
                      'arrows': [{'from': 'a7', 'to': 'b6', 'color': '#c2410c'}]},
                     {'san': 'Kxg5',
                      'purpose': 'Win the kingside pawn and leave a protected extra pawn.',
                      'explanation': 'White captures the pawn on g5. White’s king on g5 protects the '
                                     'remaining pawn on g4, while Black’s king is far away on b6. White has '
                                     'won the pawn ending: the outside passer was a decoy that let the king '
                                     'win the other wing.',
                      'highlights': {'g5': 'cue-key', 'g4': 'cue-target', 'b6': 'cue-enemy'},
                      'arrows': [{'from': 'f5', 'to': 'g5', 'color': '#16834a'}]}],
  'solution_intro': 'Follow the two choices available to Black. In the main line, the king chases the '
                    'outside passer and White wins on the kingside. In the alternative, Black stays nearer '
                    'the kingside and the a-pawn promotes.',
  'required_first_move': 'a5',
  'solution_variations': [{'id': 'main',
                           'label': 'Main line — Black chases the passer',
                           'intro': 'Black takes the a-pawn, but White’s king uses the time to win the '
                                    'g5-pawn.',
                           'steps': [{'san': 'a5',
                                      'purpose': 'Advance the outside passer and force Black to choose '
                                                 'between chasing it and guarding the kingside.',
                                      'explanation': 'The a-pawn is far from the g-file pawn group. It is an '
                                                     'outside passed pawn: Black’s king must travel a long '
                                                     'way to stop it. White uses the pawn as a decoy, not '
                                                     'simply as a race to promotion.',
                                      'highlights': {'a4': 'cue-target', 'a5': 'cue-key', 'e6': 'cue-enemy'},
                                      'arrows': [{'from': 'a4', 'to': 'a5', 'color': '#16834a'}]},
                                     {'san': 'Kd6',
                                      'purpose': 'Black takes the direct route towards the outside passer.',
                                      'explanation': 'The black king leaves the kingside and heads for the '
                                                     'a-pawn. This is the critical concession: while Black '
                                                     'spends tempi chasing the passer, White’s king will '
                                                     'enter the kingside and attack the g5-pawn.',
                                      'highlights': {'d6': 'cue-enemy', 'a5': 'cue-target', 'g5': 'cue-zone'},
                                      'arrows': [{'from': 'e6', 'to': 'd6', 'color': '#c2410c'}]},
                                     {'san': 'a6',
                                      'purpose': 'Keep the passer moving and make Black continue the chase.',
                                      'explanation': 'The pawn advances from a5 to a6. Black cannot pause to '
                                                     'return to the kingside: if the pawn is ignored, it '
                                                     'will reach a7 and then promote.',
                                      'highlights': {'a6': 'cue-key', 'd6': 'cue-enemy'},
                                      'arrows': [{'from': 'a5', 'to': 'a6', 'color': '#16834a'}]},
                                     {'san': 'Kc6',
                                      'purpose': 'Continue towards the pawn rather than abandon the '
                                                 'queenside.',
                                      'explanation': 'Black moves from d6 to c6. The king is still committed '
                                                     'to stopping the outside passer, while White’s king '
                                                     'remains ready to approach the g5-pawn.',
                                      'highlights': {'c6': 'cue-enemy', 'a6': 'cue-target'},
                                      'arrows': [{'from': 'd6', 'to': 'c6', 'color': '#c2410c'}]},
                                     {'san': 'a7',
                                      'purpose': 'Create the immediate threat of promotion.',
                                      'explanation': 'The pawn reaches a7 and threatens a8=Q. Black must '
                                                     'deal with it now; the outside pawn has done its job by '
                                                     'pulling the defending king far away from the other '
                                                     'wing.',
                                      'highlights': {'a7': 'cue-key', 'a8': 'cue-zone', 'c6': 'cue-enemy'},
                                      'arrows': [{'from': 'a6', 'to': 'a7', 'color': '#16834a'}]},
                                     {'san': 'Kb7',
                                      'purpose': 'Reach the queening square in time to capture the pawn.',
                                      'explanation': 'Black moves from c6 to b7. The king is now adjacent to '
                                                     'a7 and can capture the pawn next move. This is the '
                                                     'point of the decoy: Black can take the passer, but the '
                                                     'king has been drawn away from the kingside.',
                                      'highlights': {'b7': 'cue-enemy', 'a7': 'cue-target'},
                                      'arrows': [{'from': 'c6', 'to': 'b7', 'color': '#c2410c'}]},
                                     {'san': 'Ke4',
                                      'purpose': 'Activate the king while Black is occupied with the a-pawn.',
                                      'explanation': 'White moves the king from e3 to e4, beginning the '
                                                     'route towards g5. The a-pawn still forces Black’s next '
                                                     'move. White’s king is now ready to approach the black '
                                                     'pawn on g5.',
                                      'highlights': {'e4': 'cue-key', 'g5': 'cue-target', 'a7': 'cue-zone'},
                                      'arrows': [{'from': 'e3', 'to': 'e4', 'color': '#16834a'}]},
                                     {'san': 'Kxa7',
                                      'purpose': 'Capture the decoy pawn; this is Black’s practical task.',
                                      'explanation': 'Black takes the a7-pawn. The pawn does not need to '
                                                     'promote to be successful: it has drawn the black king '
                                                     'from e6 all the way to a7, leaving the g5-pawn '
                                                     'undefended against White’s king.',
                                      'highlights': {'a7': 'cue-enemy', 'g5': 'cue-target'},
                                      'arrows': [{'from': 'b7', 'to': 'a7', 'color': '#c2410c'}]},
                                     {'san': 'Kf5',
                                      'purpose': 'Approach the kingside target with tempo.',
                                      'explanation': 'White’s king moves from e4 to f5. It is now one step '
                                                     'from capturing the black pawn on g5. Black’s king is '
                                                     'on a7 and cannot return in time to protect it.',
                                      'highlights': {'f5': 'cue-key', 'g5': 'cue-target', 'a7': 'cue-enemy'},
                                      'arrows': [{'from': 'e4', 'to': 'f5', 'color': '#16834a'}]},
                                     {'san': 'Kb6',
                                      'purpose': 'Black tries to return, but the kingside pawn is already '
                                                 'lost.',
                                      'explanation': 'Black moves from a7 to b6, beginning the long journey '
                                                     'back. This cannot prevent White from taking g5 on the '
                                                     'next move.',
                                      'highlights': {'b6': 'cue-enemy', 'g5': 'cue-target'},
                                      'arrows': [{'from': 'a7', 'to': 'b6', 'color': '#c2410c'}]},
                                     {'san': 'Kxg5',
                                      'purpose': 'Win the kingside pawn and leave a protected extra pawn.',
                                      'explanation': 'White captures the pawn on g5. White’s king on g5 '
                                                     'protects the remaining pawn on g4, while Black’s king '
                                                     'is far away on b6. White has won the pawn ending: the '
                                                     'outside passer was a decoy that let the king win the '
                                                     'other wing.',
                                      'highlights': {'g5': 'cue-key', 'g4': 'cue-target', 'b6': 'cue-enemy'},
                                      'arrows': [{'from': 'f5', 'to': 'g5', 'color': '#16834a'}]}]},
                          {'id': 'decline',
                           'label': 'Alternative — Black stays near the kingside',
                           'intro': 'Black refuses to chase immediately; White advances the outside passer '
                                    'all the way to promotion.',
                           'steps': [{'san': 'a5',
                                      'purpose': 'Advance the outside passer before Black can organize.',
                                      'explanation': 'The a-pawn is far from the kingside pawns. If Black '
                                                     'does not chase it immediately, White will keep '
                                                     'advancing and promote.',
                                      'highlights': {'a4': 'cue-target', 'a5': 'cue-key'},
                                      'arrows': [{'from': 'a4', 'to': 'a5', 'color': '#16834a'}]},
                                     {'san': 'Kf6',
                                      'purpose': 'Black stays nearer the kingside instead of chasing the '
                                                 'passer.',
                                      'explanation': 'Black moves from e6 to f6, trying not to be dragged '
                                                     'away from the g5-pawn. But this gives the a-pawn time '
                                                     'to advance; Black is now too far from the a-file to '
                                                     'stop promotion.',
                                      'highlights': {'f6': 'cue-enemy', 'a5': 'cue-target', 'g5': 'cue-zone'},
                                      'arrows': [{'from': 'e6', 'to': 'f6', 'color': '#c2410c'}]},
                                     {'san': 'a6',
                                      'purpose': 'Advance again; the pawn is now only two moves from '
                                                 'promotion.',
                                      'explanation': 'White moves the pawn to a6. Black must begin a long '
                                                     'journey towards the a-file, but the pawn has enough '
                                                     'time to reach a8.',
                                      'highlights': {'a6': 'cue-key', 'f6': 'cue-enemy', 'a8': 'cue-zone'},
                                      'arrows': [{'from': 'a5', 'to': 'a6', 'color': '#16834a'}]},
                                     {'san': 'Ke6',
                                      'purpose': 'Black turns back towards the pawn, but is too far behind.',
                                      'explanation': 'Black returns from f6 to e6, trying to approach the '
                                                     'a-pawn. The king still needs several moves to reach '
                                                     'the queening square, while White needs only two pawn '
                                                     'moves.',
                                      'highlights': {'e6': 'cue-enemy', 'a6': 'cue-target'},
                                      'arrows': [{'from': 'f6', 'to': 'e6', 'color': '#c2410c'}]},
                                     {'san': 'a7',
                                      'purpose': 'Reach the seventh rank and threaten to queen.',
                                      'explanation': 'The pawn reaches a7. Black’s king cannot catch it from '
                                                     'e6. The outside passer has become an immediate '
                                                     'promotion threat.',
                                      'highlights': {'a7': 'cue-key', 'a8': 'cue-zone', 'e6': 'cue-enemy'},
                                      'arrows': [{'from': 'a6', 'to': 'a7', 'color': '#16834a'}]},
                                     {'san': 'Kd6',
                                      'purpose': 'Black continues towards the queening square.',
                                      'explanation': 'Black moves from e6 to d6, but remains too far away to '
                                                     'stop a8=Q. The defender’s decision to stay near the '
                                                     'kingside has cost the race.',
                                      'highlights': {'d6': 'cue-enemy', 'a7': 'cue-target'},
                                      'arrows': [{'from': 'e6', 'to': 'd6', 'color': '#c2410c'}]},
                                     {'san': 'a8=Q',
                                      'purpose': 'Promote the outside passed pawn.',
                                      'explanation': 'White promotes on a8. Black’s king on d6 cannot '
                                                     'capture the queen, and the pawn has reached its goal '
                                                     'because Black did not chase it in time. The two '
                                                     'branches show the dilemma: chase the passer and lose '
                                                     'the kingside pawn, or stay and allow promotion.',
                                      'highlights': {'a8': 'cue-key', 'd6': 'cue-enemy'},
                                      'arrows': [{'from': 'a7', 'to': 'a8', 'color': '#16834a'}]}]}]},
 {'id': 4,
  'module': 'King and Pawn Endgames',
  'title': 'Shouldering to Win a Pawn',
  'level': 'Advanced',
  'player': 'w',
  'fen': '4k3/8/1p6/5K2/8/8/2P5/8 w - - 0 1',
  'objective': 'Use the king to shoulder the defender away from a target pawn, win that pawn, and escort '
               'your own passer to promotion.',
  'lesson': 'The white king must first occupy the route that Black needs to defend the b6-pawn. 1.Ke6! is '
            'the shoulder: it restricts the black king and prepares White to approach b6. White does not '
            'rush the c-pawn. After the target pawn falls, the king supports the c-pawn from the side as it '
            'advances. The final sequence shows why the king must remain close enough to protect c6 and c7.',
  'task': 'Find the king move that takes away Black’s useful route. Follow the king’s approach to b6, then '
          'calculate how the white king protects the c-pawn all the way to promotion.',
  'strategic_idea': 'Shoulder the defending king away from the target, capture the blocker, then use your '
                    'king to escort the passer.',
  'best_move_summary': '1.Ke6! — occupy the key shoulder square before advancing the c-pawn.',
  'opponent_responses_and_alternatives': 'Black can try to keep the king active with ...Kf8 or create '
                                         'immediate counterplay with ...b5. The main line follows the king '
                                         'defence; the variation shows the pawn-break attempt.',
  'conclusion': 'A shoulder is useful only if it creates a concrete gain. Here it restricts Black, allows '
                'Kxb6, and leaves White’s king close enough to escort the c-pawn.',
  'sample_answer': 'White starts with 1.Ke6!, restricts the black king, wins the b6-pawn with Kxb6, and then '
                   'advances the c-pawn while the king protects it. The pawn reaches c8 and promotes.',
  'sample_explanation': 'The king leads the operation. First it denies Black the route to b6; then it '
                        'captures the blocker. Once the c-pawn advances, the white king stays on b6 and '
                        'protects c6 and c7. Black’s king cannot capture the pawn because those squares are '
                        'controlled.',
  'board_cues': {'highlights': {'f5': 'cue-king', 'e8': 'cue-enemy', 'b6': 'cue-target', 'e6': 'cue-key'},
                 'arrows': [{'from': 'f5', 'to': 'e6', 'color': '#16834a'}]},
  'solution_steps': [{'san': 'Ke6',
                      'purpose': 'Take the shoulder square.',
                      'explanation': 'The king moves from f5 to e6. From e6 it restricts the black king’s '
                                     'route toward b6; this is the shoulder, not a pawn race.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'Kf8',
                      'purpose': 'Black keeps the king active.',
                      'explanation': 'Black moves toward f8 to stay active, but White has already occupied '
                                     'the critical route.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'c4',
                      'purpose': 'Prepare the pawn’s route without releasing the shoulder.',
                      'explanation': 'The c-pawn advances to c4, creating a base for the later passer while '
                                     'the king remains active.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'Ke8',
                      'purpose': 'Black tries to return toward the queenside.',
                      'explanation': 'Black heads back toward the queenside, but the white king is already '
                                     'better placed.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'Kd6',
                      'purpose': 'Bring the king closer to the target.',
                      'explanation': 'White’s king steps to d6 and prepares to approach the b6-pawn.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'Kf7',
                      'purpose': 'Black stays near the pawn.',
                      'explanation': 'Black keeps the king near the queenside, but cannot regain the route.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'Kc6',
                      'purpose': 'Approach the b6-pawn while controlling key squares.',
                      'explanation': 'The white king reaches c6, controlling b7 and supporting the capture '
                                     'of b6.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'Ke6',
                      'purpose': 'Black tries to hold the queenside.',
                      'explanation': 'Black tries to hold the pawn, but the white king is ready to take it.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'Kxb6',
                      'purpose': 'Remove the blocking pawn.',
                      'explanation': 'Kxb6 removes the target pawn. The original shoulder has turned into a '
                                     'concrete pawn win.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'Kf5',
                      'purpose': 'Black turns toward the remaining passer.',
                      'explanation': 'Black approaches the c-pawn, but White’s king is close enough to '
                                     'escort it.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'c5',
                      'purpose': 'Start the passer only after the blocker is gone.',
                      'explanation': 'The c-pawn advances to c5; the king on b6 protects c5.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'Ke4',
                      'purpose': 'Black approaches, but the king is too far away.',
                      'explanation': 'Black approaches from e5 to e4, but cannot enter the king’s protective '
                                     'zone.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'c6',
                      'purpose': 'Advance with the king protecting the pawn.',
                      'explanation': 'The pawn reaches c6, still protected by the king on b6.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'Kd5',
                      'purpose': 'Black tries to blockade the pawn.',
                      'explanation': 'Black moves to d5 to challenge the passer, but c6 is protected.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'c7',
                      'purpose': 'Advance to the seventh rank under king protection.',
                      'explanation': 'The pawn advances to c7; the king on b6 protects c7.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'Kd6',
                      'purpose': 'Black cannot capture the protected pawn.',
                      'explanation': 'Black’s king cannot capture c7 because the white king controls that '
                                     'square.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'c8=Q',
                      'purpose': 'Promote the supported passer.',
                      'explanation': 'The pawn promotes on c8. The shoulder has enabled the king to win the '
                                     'blocker and escort the passer.',
                      'highlights': {},
                      'arrows': []}],
  'solution_intro': 'Main line: White shoulders the defender, wins b6, and escorts the c-pawn to promotion.',
  'solution_variations': [{'id': 'main',
                           'label': 'Main line',
                           'intro': 'Main line: White shoulders the defender, wins b6, and escorts the '
                                    'c-pawn to promotion.',
                           'steps': [{'san': 'Ke6',
                                      'purpose': 'Take the shoulder square.',
                                      'explanation': 'The king moves from f5 to e6. From e6 it restricts the '
                                                     'black king’s route toward b6; this is the shoulder, '
                                                     'not a pawn race.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kf8',
                                      'purpose': 'Black keeps the king active.',
                                      'explanation': 'Black moves toward f8 to stay active, but White has '
                                                     'already occupied the critical route.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'c4',
                                      'purpose': 'Prepare the pawn’s route without releasing the shoulder.',
                                      'explanation': 'The c-pawn advances to c4, creating a base for the '
                                                     'later passer while the king remains active.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Ke8',
                                      'purpose': 'Black tries to return toward the queenside.',
                                      'explanation': 'Black heads back toward the queenside, but the white '
                                                     'king is already better placed.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kd6',
                                      'purpose': 'Bring the king closer to the target.',
                                      'explanation': 'White’s king steps to d6 and prepares to approach the '
                                                     'b6-pawn.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kf7',
                                      'purpose': 'Black stays near the pawn.',
                                      'explanation': 'Black keeps the king near the queenside, but cannot '
                                                     'regain the route.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kc6',
                                      'purpose': 'Approach the b6-pawn while controlling key squares.',
                                      'explanation': 'The white king reaches c6, controlling b7 and '
                                                     'supporting the capture of b6.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Ke6',
                                      'purpose': 'Black tries to hold the queenside.',
                                      'explanation': 'Black tries to hold the pawn, but the white king is '
                                                     'ready to take it.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kxb6',
                                      'purpose': 'Remove the blocking pawn.',
                                      'explanation': 'Kxb6 removes the target pawn. The original shoulder '
                                                     'has turned into a concrete pawn win.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kf5',
                                      'purpose': 'Black turns toward the remaining passer.',
                                      'explanation': 'Black approaches the c-pawn, but White’s king is close '
                                                     'enough to escort it.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'c5',
                                      'purpose': 'Start the passer only after the blocker is gone.',
                                      'explanation': 'The c-pawn advances to c5; the king on b6 protects c5.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Ke4',
                                      'purpose': 'Black approaches, but the king is too far away.',
                                      'explanation': 'Black approaches from e5 to e4, but cannot enter the '
                                                     'king’s protective zone.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'c6',
                                      'purpose': 'Advance with the king protecting the pawn.',
                                      'explanation': 'The pawn reaches c6, still protected by the king on '
                                                     'b6.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kd5',
                                      'purpose': 'Black tries to blockade the pawn.',
                                      'explanation': 'Black moves to d5 to challenge the passer, but c6 is '
                                                     'protected.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'c7',
                                      'purpose': 'Advance to the seventh rank under king protection.',
                                      'explanation': 'The pawn advances to c7; the king on b6 protects c7.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kd6',
                                      'purpose': 'Black cannot capture the protected pawn.',
                                      'explanation': 'Black’s king cannot capture c7 because the white king '
                                                     'controls that square.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'c8=Q',
                                      'purpose': 'Promote the supported passer.',
                                      'explanation': 'The pawn promotes on c8. The shoulder has enabled the '
                                                     'king to win the blocker and escort the passer.',
                                      'highlights': {},
                                      'arrows': []}]},
                          {'id': 'defence',
                           'label': 'Defensive variation',
                           'intro': 'Defensive variation: Black tries ...b5 immediately. White keeps the '
                                    'king active and captures the advanced pawn.',
                           'steps': [{'san': 'Ke6',
                                      'purpose': 'Take the shoulder square.',
                                      'explanation': 'The king occupies e6, denying Black the direct route '
                                                     'toward b6.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'b5',
                                      'purpose': 'Black creates the most direct pawn counterplay.',
                                      'explanation': 'Black pushes the b-pawn to b5 rather than waiting '
                                                     'passively. This is a practical counterplay attempt.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kd5',
                                      'purpose': 'White’s king stays in front of the queenside route.',
                                      'explanation': 'White’s king moves to d5 and keeps control of the '
                                                     'critical entry squares.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'b4',
                                      'purpose': 'Black advances again, trying to distract the king.',
                                      'explanation': 'Black advances to b4, trying to create a passer before '
                                                     'White can capture b6.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kc4',
                                      'purpose': 'White approaches the pawn from the side.',
                                      'explanation': 'White approaches from d5 to c4 and prepares to capture '
                                                     'the advanced pawn.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'b3',
                                      'purpose': 'Black pushes the pawn to b3.',
                                      'explanation': 'Black pushes to b3, but the pawn is now within the '
                                                     'white king’s reach.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kxb3',
                                      'purpose': 'White captures the advanced pawn; the king has contained '
                                                 'the counterplay.',
                                      'explanation': 'Kxb3 removes the counter-passer. The shoulder has '
                                                     'neutralized Black’s pawn break.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kf8',
                                      'purpose': 'Black retreats, and White has won the b-pawn.',
                                      'explanation': 'Black moves the king away; White has won the pawn and '
                                                     'can then convert the remaining c-pawn.',
                                      'highlights': {},
                                      'arrows': []}]}],
  'prompt_x_standard': 'Complete main line and defensive variation with a move-by-move explanation for every '
                       'move.'},
 {'id': 5,
  'module': 'King and Pawn Endgames',
  'title': 'Connected Passed Pawns',
  'level': 'Intermediate',
  'player': 'w',
  'fen': '8/4k3/2P5/1P6/8/4K3/8/8 w - - 0 1',
  'objective': 'Coordinate two connected passed pawns so that one supports the other’s advance and the '
               'defender cannot stop both.',
  'lesson': 'The key is not to push the c-pawn immediately. White’s king first improves its position, then '
            'the b-pawn advances. Once the b-pawn reaches b7, the c6-pawn protects it. Black can capture the '
            'supporting c-pawn, but that costs the time needed to stop promotion. The two pawns work '
            'together: one protects the other until the defender is forced to take it.',
  'task': 'Improve the king first. Then advance the b-pawn and identify which pawn protects it on b7. '
          'Calculate what happens if Black captures the supporting pawn.',
  'strategic_idea': 'Use king activity to support the connected passers; advance the protected pawn while '
                    'the other pawn ties down the defending king.',
  'best_move_summary': '1.Kd4! is the engine-preferred start; the model line uses 1.Ke4! as a clear winning '
                       'route that demonstrates how the c6-pawn supports the b-pawn on b7.',
  'opponent_responses_and_alternatives': 'Black’s most resilient response is ...Ke6, keeping the king close '
                                         'to the queenside. If White advances b6 and b7, Black can capture '
                                         'c6, but the b-pawn then promotes.',
  'conclusion': 'A protected passer is powerful because the supporting pawn makes capture unsafe. When the '
                'support is captured, the defender may lose the tempo needed to stop the advanced pawn.',
  'sample_answer': 'White plays 1.Ke4!, then 2.b6 and 3.b7. The c6-pawn protects b7. Black can capture the '
                   'c6-pawn with ...Kxc6, but 4.b8=Q promotes.',
  'sample_explanation': 'The support relationship changes as the pawns advance. At the critical moment, the '
                        'c6-pawn protects the b7-pawn. Black can remove that support only by spending a '
                        'move, and White uses that tempo to promote.',
  'board_cues': {'highlights': {'b5': 'cue-key',
                                'c6': 'cue-target',
                                'e3': 'cue-king',
                                'e7': 'cue-enemy',
                                'c7': 'cue-warn'},
                 'arrows': [{'from': 'b5', 'to': 'c6', 'color': '#16834a'},
                            {'from': 'c6', 'to': 'c7', 'color': '#16834a'},
                            {'from': 'b5', 'to': 'b6', 'color': '#16834a'}]},
  'solution_steps': [{'san': 'Ke4',
                      'purpose': 'Centralize the king before advancing the pawns.',
                      'explanation': 'The king moves from e3 to e4. White improves the king before '
                                     'committing the pawn structure.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'Ke6',
                      'purpose': 'Black brings the king toward the connected passers.',
                      'explanation': 'Black moves to e6 and heads toward the queenside. This is a serious '
                                     'defensive route.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'b6',
                      'purpose': 'Advance the b-pawn while keeping the c-pawn’s support.',
                      'explanation': 'The b-pawn advances to b6. The c6-pawn remains in place and now '
                                     'protects the b7 square.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'Kd6',
                      'purpose': 'Black approaches the pawns.',
                      'explanation': 'Black moves from e6 to d6, trying to approach the passer.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'b7',
                      'purpose': 'Create a protected seventh-rank passer.',
                      'explanation': 'The b-pawn reaches b7. It is protected by the white pawn on c6, so '
                                     'Black cannot simply take it.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'Kxc6',
                      'purpose': 'Black captures the supporting pawn, but loses the race.',
                      'explanation': 'Black captures the c6-pawn. This removes the support, but the move '
                                     'gives White the tempo to promote.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'b8=Q',
                      'purpose': 'Promote immediately.',
                      'explanation': 'The b-pawn advances to b8 and becomes a queen. The connected-pawn plan '
                                     'has succeeded.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'Kc5',
                      'purpose': 'Black approaches the new queen, but promotion has succeeded.',
                      'explanation': 'Black moves the king toward the promoted queen; the decisive result is '
                                     'already achieved.',
                      'highlights': {},
                      'arrows': []}],
  'solution_intro': 'Main line: the king supports the connected pawns, the b-pawn reaches b7, and promotion '
                    'follows even after the support pawn is captured.',
  'solution_variations': [{'id': 'main',
                           'label': 'Main line',
                           'intro': 'Main line: the king supports the connected pawns, the b-pawn reaches '
                                    'b7, and promotion follows even after the support pawn is captured.',
                           'steps': [{'san': 'Ke4',
                                      'purpose': 'Centralize the king before advancing the pawns.',
                                      'explanation': 'The king moves from e3 to e4. White improves the king '
                                                     'before committing the pawn structure.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Ke6',
                                      'purpose': 'Black brings the king toward the connected passers.',
                                      'explanation': 'Black moves to e6 and heads toward the queenside. This '
                                                     'is a serious defensive route.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'b6',
                                      'purpose': 'Advance the b-pawn while keeping the c-pawn’s support.',
                                      'explanation': 'The b-pawn advances to b6. The c6-pawn remains in '
                                                     'place and now protects the b7 square.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kd6',
                                      'purpose': 'Black approaches the pawns.',
                                      'explanation': 'Black moves from e6 to d6, trying to approach the '
                                                     'passer.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'b7',
                                      'purpose': 'Create a protected seventh-rank passer.',
                                      'explanation': 'The b-pawn reaches b7. It is protected by the white '
                                                     'pawn on c6, so Black cannot simply take it.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kxc6',
                                      'purpose': 'Black captures the supporting pawn, but loses the race.',
                                      'explanation': 'Black captures the c6-pawn. This removes the support, '
                                                     'but the move gives White the tempo to promote.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'b8=Q',
                                      'purpose': 'Promote immediately.',
                                      'explanation': 'The b-pawn advances to b8 and becomes a queen. The '
                                                     'connected-pawn plan has succeeded.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kc5',
                                      'purpose': 'Black approaches the new queen, but promotion has '
                                                 'succeeded.',
                                      'explanation': 'Black moves the king toward the promoted queen; the '
                                                     'decisive result is already achieved.',
                                      'highlights': {},
                                      'arrows': []}]},
                          {'id': 'defence',
                           'label': 'Defensive variation',
                           'intro': 'Defensive variation: Black uses the king to blockade the queenside. '
                                    'Notice how the pawns still restrict the defending king.',
                           'steps': [{'san': 'Kd4',
                                      'purpose': 'Centralize the king.',
                                      'explanation': 'The king moves from e3 to d4, improving its position '
                                                     'before the pawn race.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kd6',
                                      'purpose': 'Black mirrors the king’s approach.',
                                      'explanation': 'Black steps toward d6 to contest the queenside.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kc4',
                                      'purpose': 'Keep the king active and support the pawn advance.',
                                      'explanation': 'White’s king advances to c4 and supports the connected '
                                                     'passers.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kc7',
                                      'purpose': 'Black moves toward the queenside.',
                                      'explanation': 'Black moves to c7, trying to blockade the c-pawn and '
                                                     'b-pawn.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kc5',
                                      'purpose': 'The white king takes an advanced supporting square.',
                                      'explanation': 'White’s king reaches c5, taking away useful squares.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kc8',
                                      'purpose': 'Black tries to blockade the pawns.',
                                      'explanation': 'Black moves to c8 to hold the promotion route.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'b6',
                                      'purpose': 'Advance the b-pawn while retaining the c-pawn’s support.',
                                      'explanation': 'The b-pawn advances to b6. The c6-pawn supports the '
                                                     'next advance to b7.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kd8',
                                      'purpose': 'Black tries to occupy the promotion route.',
                                      'explanation': 'Black moves to d8, keeping close to the queening '
                                                     'squares.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'b7',
                                      'purpose': 'The b-pawn reaches the seventh rank.',
                                      'explanation': 'The pawn reaches b7 and creates a promotion threat.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kc7',
                                      'purpose': 'Black continues to blockade; White’s connected pawns still '
                                                 'require precise king support.',
                                      'explanation': 'Black stays near the promotion square; this branch '
                                                     'illustrates the blockade plan rather than a forced '
                                                     'immediate promotion.',
                                      'highlights': {},
                                      'arrows': []}]}],
  'prompt_x_standard': 'Complete main line and defensive variation with a move-by-move explanation for every '
                       'move.'},
 {'id': 6,
  'module': 'King and Pawn Endgames',
  'title': 'Pawn Breakthrough',
  'level': 'Advanced',
  'player': 'w',
  'fen': '8/2K1k3/ppp5/1PPP4/8/8/8/8 w - - 0 1',
  'objective': 'Break through a connected pawn chain with a forcing check, clear the blockers, and promote '
               'before Black’s counter-pawns arrive.',
  'lesson': 'White’s pawns face a compact black pawn chain. The forcing move is 1.d6+!, which checks the '
            'king and gains a tempo. White then uses cxb6 to remove a blocker and create a passed b-pawn. '
            'Black’s a-pawn can capture b5, but that does not stop the passer. The b-pawn promotes, and '
            'White’s king removes the remaining c-pawn before the last black passer can become dangerous.',
  'task': 'Find the checking pawn advance. After Black answers, choose the capture that clears the route. '
          'Track both pawn races until White promotes and neutralizes Black’s counterplay.',
  'strategic_idea': 'A breakthrough is a sequence of forcing pawn advances and captures that changes the '
                    'structure and creates a passer.',
  'best_move_summary': '1.d6+! — the check forces Black to spend a tempo before White breaks through with '
                       'cxb6.',
  'opponent_responses_and_alternatives': 'Black can retreat with ...Ke6 or ...Kf6. Both allow a '
                                         'breakthrough, but the pawn captures and promotion route differ.',
  'conclusion': 'Do not count the pawns one by one. Calculate the forcing sequence: check, remove a blocker, '
                'advance the passer, and account for the opponent’s counter-pawn.',
  'sample_answer': 'White starts with 1.d6+!, then 2.cxb6. After ...axb5, the b-pawn advances to b7 and '
                   'promotes on b8. White’s king captures the remaining c6-pawn, and the queen removes '
                   'Black’s b-pawn.',
  'sample_explanation': 'The check gains a tempo. The c-pawn captures the b6-blocker, and the b-pawn becomes '
                        'a passer. Black’s counter-pawn advances, but White promotes first and uses the king '
                        'and queen to stop the remaining threat.',
  'board_cues': {'highlights': {'d5': 'cue-target',
                                'd6': 'cue-key',
                                'a6': 'cue-enemy',
                                'b6': 'cue-enemy',
                                'b5': 'cue-target',
                                'c5': 'cue-target',
                                'c6': 'cue-enemy',
                                'c7': 'cue-king'},
                 'arrows': [{'from': 'd5', 'to': 'd6', 'color': '#16834a'},
                            {'from': 'b5', 'to': 'a6', 'color': '#16834a'},
                            {'from': 'c5', 'to': 'b6', 'color': '#16834a'}]},
  'solution_steps': [{'san': 'd6+',
                      'purpose': 'Give check to gain a tempo.',
                      'explanation': 'The d-pawn advances from d5 to d6 with check. Black must answer before '
                                     'continuing the pawn race.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'Ke6',
                      'purpose': 'Black moves out of check.',
                      'explanation': 'The black king moves from e7 to e6 to escape check.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'cxb6',
                      'purpose': 'Remove the b6-blocker and create a passer.',
                      'explanation': 'The c-pawn captures the black pawn on b6. This removes a blocker and '
                                     'leaves a white pawn on b6.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'axb5',
                      'purpose': 'Black captures a pawn to create counterplay.',
                      'explanation': 'The a6-pawn captures the white pawn on b5. Black creates a '
                                     'counter-pawn, but White’s b-pawn is ready to run.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'b7',
                      'purpose': 'Advance the passed pawn.',
                      'explanation': 'The white b-pawn advances to b7, one square from promotion.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'b4',
                      'purpose': 'Black pushes its counter-pawn.',
                      'explanation': 'Black advances its b-pawn from b5 to b4, trying to create a competing '
                                     'passer.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'b8=Q',
                      'purpose': 'Promote before the counter-pawn can queen.',
                      'explanation': 'The white pawn promotes on b8. White queens before Black’s '
                                     'counter-pawn can promote.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'b3',
                      'purpose': 'Black advances again, trying to create a second passer.',
                      'explanation': 'Black pushes the counter-pawn to b3.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'Kxc6',
                      'purpose': 'Use the king to remove the remaining c-pawn.',
                      'explanation': 'The white king captures the black c6-pawn, removing another source of '
                                     'counterplay.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'b2',
                      'purpose': 'Black pushes the last counter-pawn.',
                      'explanation': 'Black advances to b2, threatening to promote.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'Qxb2',
                      'purpose': 'The queen captures it and ends the counterplay.',
                      'explanation': 'The queen travels down the b-file and captures the pawn on b2. The '
                                     'breakthrough has converted into a decisive material advantage.',
                      'highlights': {},
                      'arrows': []}],
  'solution_intro': 'Main line: White checks, clears the b-file, promotes, and removes Black’s counter-pawn.',
  'solution_variations': [{'id': 'main',
                           'label': 'Main line',
                           'intro': 'Main line: White checks, clears the b-file, promotes, and removes '
                                    'Black’s counter-pawn.',
                           'steps': [{'san': 'd6+',
                                      'purpose': 'Give check to gain a tempo.',
                                      'explanation': 'The d-pawn advances from d5 to d6 with check. Black '
                                                     'must answer before continuing the pawn race.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Ke6',
                                      'purpose': 'Black moves out of check.',
                                      'explanation': 'The black king moves from e7 to e6 to escape check.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'cxb6',
                                      'purpose': 'Remove the b6-blocker and create a passer.',
                                      'explanation': 'The c-pawn captures the black pawn on b6. This removes '
                                                     'a blocker and leaves a white pawn on b6.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'axb5',
                                      'purpose': 'Black captures a pawn to create counterplay.',
                                      'explanation': 'The a6-pawn captures the white pawn on b5. Black '
                                                     'creates a counter-pawn, but White’s b-pawn is ready to '
                                                     'run.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'b7',
                                      'purpose': 'Advance the passed pawn.',
                                      'explanation': 'The white b-pawn advances to b7, one square from '
                                                     'promotion.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'b4',
                                      'purpose': 'Black pushes its counter-pawn.',
                                      'explanation': 'Black advances its b-pawn from b5 to b4, trying to '
                                                     'create a competing passer.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'b8=Q',
                                      'purpose': 'Promote before the counter-pawn can queen.',
                                      'explanation': 'The white pawn promotes on b8. White queens before '
                                                     'Black’s counter-pawn can promote.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'b3',
                                      'purpose': 'Black advances again, trying to create a second passer.',
                                      'explanation': 'Black pushes the counter-pawn to b3.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kxc6',
                                      'purpose': 'Use the king to remove the remaining c-pawn.',
                                      'explanation': 'The white king captures the black c6-pawn, removing '
                                                     'another source of counterplay.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'b2',
                                      'purpose': 'Black pushes the last counter-pawn.',
                                      'explanation': 'Black advances to b2, threatening to promote.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Qxb2',
                                      'purpose': 'The queen captures it and ends the counterplay.',
                                      'explanation': 'The queen travels down the b-file and captures the '
                                                     'pawn on b2. The breakthrough has converted into a '
                                                     'decisive material advantage.',
                                      'highlights': {},
                                      'arrows': []}]},
                          {'id': 'defence',
                           'label': 'Defensive variation',
                           'intro': 'Defensive variation: Black chooses ...Kf6 and tries a different '
                                    'counter-pawn plan; White’s d-pawn still promotes with check.',
                           'steps': [{'san': 'd6+',
                                      'purpose': 'Give check to force the king away.',
                                      'explanation': 'The d-pawn advances with check, forcing Black to '
                                                     'respond.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kf6',
                                      'purpose': 'Black chooses the other central retreat.',
                                      'explanation': 'The king moves to f6 rather than e6. This is the '
                                                     'alternative defensive route.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'cxb6',
                                      'purpose': 'Remove the b6-blocker.',
                                      'explanation': 'White captures on b6, opening the b-file and clearing '
                                                     'a path for the passer.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'c5',
                                      'purpose': 'Black advances the c-pawn to create counterplay.',
                                      'explanation': 'Black advances the c-pawn to c5, trying to create '
                                                     'counterplay on the other wing.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'd7',
                                      'purpose': 'Advance the d-pawn toward promotion.',
                                      'explanation': 'White advances the d-pawn to d7. The promotion threat '
                                                     'is now immediate.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'a5',
                                      'purpose': 'Black pushes the a-pawn, hoping to create a second passer.',
                                      'explanation': 'Black pushes the a-pawn to a5, but the passer is too '
                                                     'far advanced.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'd8=Q+',
                                      'purpose': 'Promote with check.',
                                      'explanation': 'The d-pawn promotes on d8 with check. The queen '
                                                     'arrives with tempo, so Black cannot simply capture it.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Ke6',
                                      'purpose': 'Black moves out of check; White has a queen and the '
                                                 'breakthrough has succeeded.',
                                      'explanation': 'Black moves the king to e6; White has completed the '
                                                     'breakthrough.',
                                      'highlights': {},
                                      'arrows': []}]}],
  'prompt_x_standard': 'Complete main line and defensive variation with a move-by-move explanation for every '
                       'move.'},
 {'id': 7,
  'module': 'Rook Endgames',
  'title': 'Rook Behind Passer',
  'level': 'Intermediate',
  'player': 'w',
  'fen': '7r/4k3/8/P7/8/8/8/R5K1 w - - 0 1',
  'objective': 'Understand why a rook behind a passed pawn supports its advance, while an active defending '
               'rook can restrain or eliminate the passer.',
  'lesson': 'White’s rook stands behind the a-pawn, the ideal supporting placement. However, the position is '
            'drawn with accurate defence. Black activates the king, then places the rook behind the passer '
            'on a8. When the pawn advances to a7, Black’s king supports the rook’s capture. White can '
            'exchange rooks, but the remaining king-and-pawn ending is drawn. The lesson is about the '
            'principle, not an automatic win.',
  'task': 'Advance the a-pawn and watch Black activate the king and place the rook behind it. Calculate the '
          'rook exchange and identify the resulting endgame.',
  'strategic_idea': 'A rook behind a passed pawn supports it; the defending rook can use the same file to '
                    'restrain and capture it.',
  'best_move_summary': '1.a6 is playable, but it does not win by itself. Black’s ...Kd6 and ...Ra8 '
                       'coordinate king and rook to stop the passer.',
  'opponent_responses_and_alternatives': 'Black can approach with ...Kd6 before playing ...Ra8, or use '
                                         '...Ra8 immediately. Both plans aim to place the rook behind the '
                                         'pawn.',
  'conclusion': 'The rook-behind-passer rule works for both sides. A passer is not decisive if the opponent '
                'can activate the king and get the rook behind it.',
  'sample_answer': 'White can advance 1.a6, but Black responds ...Kd6 and ...Ra8. After the pawn reaches a7, '
                   'Black’s king supports ...Rxa7. The rooks are exchanged and the king-and-pawn ending is '
                   'drawn.',
  'sample_explanation': 'The key defensive idea is not to chase the pawn with the rook from the side. Black '
                        'first brings the king closer, then places the rook behind the passer. The king '
                        'protects the rook’s capture, so White cannot promote.',
  'board_cues': {'highlights': {'a5': 'cue-target',
                                'a1': 'cue-key',
                                'h8': 'cue-enemy',
                                'e7': 'cue-enemy',
                                'a8': 'cue-key'},
                 'arrows': [{'from': 'a5', 'to': 'a6', 'color': '#16834a'},
                            {'from': 'a1', 'to': 'a4', 'color': '#16834a'},
                            {'from': 'h8', 'to': 'a8', 'color': '#c2410c'}]},
  'solution_steps': [{'san': 'a6',
                      'purpose': 'Advance the passer to create a distant promotion threat.',
                      'explanation': 'White advances the pawn, but must still account for Black’s active '
                                     'rook defence.'},
                     {'san': 'Kd6',
                      'purpose': 'Activate the king toward the queenside pawn.',
                      'explanation': 'Black brings the king toward the queenside to support the defence of '
                                     'the passer.'},
                     {'san': 'Kf2',
                      'purpose': 'Improve the king before advancing the passer further.',
                      'explanation': 'White activates the king rather than moving the rook away from its '
                                     'useful position.'},
                     {'san': 'Kc5',
                      'purpose': 'Approach the passed pawn while keeping the rook active.',
                      'explanation': 'Black’s king moves closer to the a-pawn and supports the rook’s '
                                     'defensive plan.'},
                     {'san': 'Ke3',
                      'purpose': 'Centralize the king to support the pawn advance.',
                      'explanation': 'White improves the king, but the pawn still needs to be protected '
                                     'against the rook.'},
                     {'san': 'Ra8',
                      'purpose': 'Place the rook behind the passer to control its file.',
                      'explanation': 'Black swings the rook across the eighth rank and places it behind '
                                     'White’s passed pawn.'},
                     {'san': 'a7',
                      'purpose': 'Advance to the seventh rank.',
                      'explanation': 'White pushes the pawn, but Black’s rook is now directly behind it.'},
                     {'san': 'Kb6',
                      'purpose': "Black's king approaches while the rook stays behind.",
                      'explanation': 'Black’s king approaches the pawn and supports the rook’s capture.'},
                     {'san': 'Kd4',
                      'purpose': 'Bring the king closer to support the rook exchange.',
                      'explanation': 'White approaches the queenside, but cannot prevent the rook from '
                                     'capturing the passer.'},
                     {'san': 'Rxa7',
                      'purpose': 'Capture the passed pawn with the rook.',
                      'explanation': 'Black’s rook captures the pawn from behind, eliminating White’s '
                                     'promotion threat.'},
                     {'san': 'Rxa7',
                      'purpose': 'Exchange the rooks and reach a drawn king ending.',
                      'explanation': 'White’s rook captures Black’s rook, removing the remaining major '
                                     'piece.'},
                     {'san': 'Kxa7',
                      'purpose': 'Reach a drawn king ending.',
                      'explanation': 'Black’s king recaptures the rook. With no pawns or rooks remaining, '
                                     'the position is drawn.'}],
  'solution_intro': 'Main line: White advances the passer, but Black’s king and rook coordinate to exchange '
                    'it.',
  'solution_variations': [{'id': 'main',
                           'label': 'Main line',
                           'intro': 'Main line: White advances the passer, but Black’s king and rook '
                                    'coordinate to exchange it.',
                           'steps': [{'san': 'a6',
                                      'purpose': 'Advance the passer to create a distant promotion threat.',
                                      'explanation': 'White advances the pawn, but must still account for '
                                                     'Black’s active rook defence.'},
                                     {'san': 'Kd6',
                                      'purpose': 'Activate the king toward the queenside pawn.',
                                      'explanation': 'Black brings the king toward the queenside to support '
                                                     'the defence of the passer.'},
                                     {'san': 'Kf2',
                                      'purpose': 'Improve the king before advancing the passer further.',
                                      'explanation': 'White activates the king rather than moving the rook '
                                                     'away from its useful position.'},
                                     {'san': 'Kc5',
                                      'purpose': 'Approach the passed pawn while keeping the rook active.',
                                      'explanation': 'Black’s king moves closer to the a-pawn and supports '
                                                     'the rook’s defensive plan.'},
                                     {'san': 'Ke3',
                                      'purpose': 'Centralize the king to support the pawn advance.',
                                      'explanation': 'White improves the king, but the pawn still needs to '
                                                     'be protected against the rook.'},
                                     {'san': 'Ra8',
                                      'purpose': 'Place the rook behind the passer to control its file.',
                                      'explanation': 'Black swings the rook across the eighth rank and '
                                                     'places it behind White’s passed pawn.'},
                                     {'san': 'a7',
                                      'purpose': 'Advance to the seventh rank.',
                                      'explanation': 'White pushes the pawn, but Black’s rook is now '
                                                     'directly behind it.'},
                                     {'san': 'Kb6',
                                      'purpose': "Black's king approaches while the rook stays behind.",
                                      'explanation': 'Black’s king approaches the pawn and supports the '
                                                     'rook’s capture.'},
                                     {'san': 'Kd4',
                                      'purpose': 'Bring the king closer to support the rook exchange.',
                                      'explanation': 'White approaches the queenside, but cannot prevent the '
                                                     'rook from capturing the passer.'},
                                     {'san': 'Rxa7',
                                      'purpose': 'Capture the passed pawn with the rook.',
                                      'explanation': 'Black’s rook captures the pawn from behind, '
                                                     'eliminating White’s promotion threat.'},
                                     {'san': 'Rxa7',
                                      'purpose': 'Exchange the rooks and reach a drawn king ending.',
                                      'explanation': 'White’s rook captures Black’s rook, removing the '
                                                     'remaining major piece.'},
                                     {'san': 'Kxa7',
                                      'purpose': 'Reach a drawn king ending.',
                                      'explanation': 'Black’s king recaptures the rook. With no pawns or '
                                                     'rooks remaining, the position is drawn.'}]},
                          {'id': 'defence',
                           'label': 'Defensive variation',
                           'intro': 'Defensive variation: Black gets the rook behind the pawn early, showing '
                                    'why the rook-behind-passer principle applies to the defender too.',
                           'steps': [{'san': 'Kf2',
                                      'purpose': 'Improve the king before pushing.',
                                      'explanation': 'White improves the king from g1 to f2 before advancing '
                                                     'the pawn.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kd7',
                                      'purpose': 'Black activates the king toward the passer.',
                                      'explanation': 'Black moves the king from e7 to d7, heading toward the '
                                                     'a-pawn.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Ke3',
                                      'purpose': 'Centralize the king and keep the rook behind the pawn.',
                                      'explanation': 'White centralizes the king on e3 while retaining the '
                                                     'rook behind the passer.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kc7',
                                      'purpose': 'Black approaches the queenside.',
                                      'explanation': 'Black moves to c7 and prepares to support the rook’s '
                                                     'blockade.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'a6',
                                      'purpose': 'Advance the passed pawn.',
                                      'explanation': 'The a-pawn advances to a6. The rook on a1 supports it '
                                                     'from behind.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Ra8',
                                      'purpose': 'Black places the rook behind the passer.',
                                      'explanation': 'Black moves the rook from h8 to a8, placing it behind '
                                                     'the white passer.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'a7',
                                      'purpose': 'Advance to the seventh rank, testing the defence.',
                                      'explanation': 'White advances to a7, but the pawn is now blockaded by '
                                                     'the black rook.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kb7',
                                      'purpose': 'Black’s king supports the rook and restrains promotion.',
                                      'explanation': 'Black’s king moves to b7 and supports the rook’s '
                                                     'control of the a-file. White cannot force promotion.',
                                      'highlights': {},
                                      'arrows': []}]}],
  'prompt_x_standard': 'Complete main line and defensive variation with a move-by-move explanation for every '
                       'move.'},
 {'id': 8,
  'module': 'Rook Endgames',
  'title': 'Lucena Bridge',
  'level': 'Advanced',
  'player': 'w',
  'fen': '1K6/1P1k4/8/8/8/8/r7/2R5 w - - 0 1',
  'objective': 'Build the Lucena bridge: use the rook to shield the king from lateral checks so the passed '
               'pawn can promote.',
  'lesson': 'White has the king and pawn on the seventh rank, but Black’s rook gives repeated checks from '
            'the side. White must coordinate the rook and king. The rook first moves to the d-file to give '
            'the king time to advance. The king walks toward b5, and the rook returns to b4. This is the '
            'bridge: the rook interposes on the checking file and is protected by the king, so Black cannot '
            'simply capture it. White can then promote.',
  'task': 'Follow the king’s route from b8 toward b5. Identify why Rb4 is safe and how it blocks the '
          'checking rook. Then promote the pawn.',
  'strategic_idea': 'The Lucena bridge uses the rook as a shield against checks while the king supports the '
                    'interposition.',
  'best_move_summary': '1.Rd1+! begins the bridge-building plan by gaining a tempo and preparing the rook’s '
                       'transfer to the fourth rank.',
  'opponent_responses_and_alternatives': 'Black’s rook can give repeated checks from the b-file. White must '
                                         'keep the king close enough to protect the rook interposition; a '
                                         'separate line shows an alternate rook route.',
  'conclusion': 'The bridge is not just a rook move. It works because the king protects the rook on b4, '
                'blocking the checking rook and allowing the pawn to promote.',
  'sample_answer': 'White gives check with 1.Rd1+, brings the rook to d4, walks the king to b5, and plays '
                   'Rb4. The rook interposes on the b-file and is protected by the king. White can then '
                   'promote the b-pawn.',
  'sample_explanation': 'The king must reach b5 before the rook interposes on b4. That king-rook '
                        'relationship is the bridge: the defending rook cannot capture the blocker because '
                        'the king protects it.',
  'board_cues': {'highlights': {'b8': 'cue-king', 'b7': 'cue-target', 'd7': 'cue-enemy', 'd4': 'cue-key'},
                 'arrows': [{'from': 'c1', 'to': 'd1', 'color': '#16834a'},
                            {'from': 'd1', 'to': 'd4', 'color': '#16834a'}]},
  'solution_steps': [{'san': 'Rd1+',
                      'purpose': 'Give check and gain a tempo.',
                      'explanation': 'The rook moves from c1 to d1 and checks the king on d7 along the '
                                     'd-file.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'Ke7',
                      'purpose': 'Black moves out of check.',
                      'explanation': 'Black moves the king from d7 to e7.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'Rd4',
                      'purpose': 'Place the rook on the fourth rank, preparing the bridge.',
                      'explanation': 'The rook moves to d4, preparing to swing across the fourth rank and '
                                     'block checks.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'Ra1',
                      'purpose': 'Black activates the rook on the first rank.',
                      'explanation': 'Black moves the rook from a2 to a1, preparing lateral checks.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'Kc7',
                      'purpose': 'Bring the king toward the promotion square.',
                      'explanation': 'The white king moves from b8 to c7 and approaches the pawn’s queening '
                                     'square.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'Rc1+',
                      'purpose': 'Black begins checking from the c-file.',
                      'explanation': 'Black moves the rook to c1 and checks along the c-file.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'Kb6',
                      'purpose': 'Advance the king while staying near the pawn.',
                      'explanation': 'The king moves to b6, staying close to the pawn and avoiding the '
                                     'check.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'Rb1+',
                      'purpose': 'Black switches to the b-file check.',
                      'explanation': 'Black shifts the rook to b1 and checks up the b-file.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'Kc6',
                      'purpose': 'Keep approaching the bridge square.',
                      'explanation': 'The king moves to c6, continuing toward the bridge square.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'Rc1+',
                      'purpose': 'Black continues the lateral checking plan.',
                      'explanation': 'Black returns to c1 with another check.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'Kb5',
                      'purpose': 'Reach the key square b5; the king will protect the rook interposition.',
                      'explanation': 'The king reaches b5. This is the key square because it will protect a '
                                     'rook on b4.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'Rb1+',
                      'purpose': 'Black gives another check on the b-file.',
                      'explanation': 'Black returns to b1 and checks along the b-file.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'Rb4',
                      'purpose': 'Build the bridge: interpose the rook on b4, protected by the king on b5.',
                      'explanation': 'Rb4 blocks the check. The rook is protected by the king on b5, so '
                                     'Black cannot capture it.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'Rb2',
                      'purpose': 'Black shifts the rook, but cannot capture the protected rook on b4.',
                      'explanation': 'Black moves the rook to b2, but the white rook on b4 still blocks the '
                                     'file and is protected.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'b8=Q',
                      'purpose': 'Promote the pawn.',
                      'explanation': 'The b-pawn promotes. The bridge has neutralized the checking rook.',
                      'highlights': {},
                      'arrows': []}],
  'solution_intro': 'Main line: the king reaches b5, the rook interposes on b4, and the pawn promotes.',
  'solution_variations': [{'id': 'main',
                           'label': 'Main line',
                           'intro': 'Main line: the king reaches b5, the rook interposes on b4, and the pawn '
                                    'promotes.',
                           'steps': [{'san': 'Rd1+',
                                      'purpose': 'Give check and gain a tempo.',
                                      'explanation': 'The rook moves from c1 to d1 and checks the king on d7 '
                                                     'along the d-file.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Ke7',
                                      'purpose': 'Black moves out of check.',
                                      'explanation': 'Black moves the king from d7 to e7.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Rd4',
                                      'purpose': 'Place the rook on the fourth rank, preparing the bridge.',
                                      'explanation': 'The rook moves to d4, preparing to swing across the '
                                                     'fourth rank and block checks.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Ra1',
                                      'purpose': 'Black activates the rook on the first rank.',
                                      'explanation': 'Black moves the rook from a2 to a1, preparing lateral '
                                                     'checks.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kc7',
                                      'purpose': 'Bring the king toward the promotion square.',
                                      'explanation': 'The white king moves from b8 to c7 and approaches the '
                                                     'pawn’s queening square.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Rc1+',
                                      'purpose': 'Black begins checking from the c-file.',
                                      'explanation': 'Black moves the rook to c1 and checks along the '
                                                     'c-file.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kb6',
                                      'purpose': 'Advance the king while staying near the pawn.',
                                      'explanation': 'The king moves to b6, staying close to the pawn and '
                                                     'avoiding the check.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Rb1+',
                                      'purpose': 'Black switches to the b-file check.',
                                      'explanation': 'Black shifts the rook to b1 and checks up the b-file.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kc6',
                                      'purpose': 'Keep approaching the bridge square.',
                                      'explanation': 'The king moves to c6, continuing toward the bridge '
                                                     'square.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Rc1+',
                                      'purpose': 'Black continues the lateral checking plan.',
                                      'explanation': 'Black returns to c1 with another check.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kb5',
                                      'purpose': 'Reach the key square b5; the king will protect the rook '
                                                 'interposition.',
                                      'explanation': 'The king reaches b5. This is the key square because it '
                                                     'will protect a rook on b4.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Rb1+',
                                      'purpose': 'Black gives another check on the b-file.',
                                      'explanation': 'Black returns to b1 and checks along the b-file.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Rb4',
                                      'purpose': 'Build the bridge: interpose the rook on b4, protected by '
                                                 'the king on b5.',
                                      'explanation': 'Rb4 blocks the check. The rook is protected by the '
                                                     'king on b5, so Black cannot capture it.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Rb2',
                                      'purpose': 'Black shifts the rook, but cannot capture the protected '
                                                 'rook on b4.',
                                      'explanation': 'Black moves the rook to b2, but the white rook on b4 '
                                                     'still blocks the file and is protected.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'b8=Q',
                                      'purpose': 'Promote the pawn.',
                                      'explanation': 'The b-pawn promotes. The bridge has neutralized the '
                                                     'checking rook.',
                                      'highlights': {},
                                      'arrows': []}]},
                          {'id': 'defence',
                           'label': 'Defensive variation',
                           'intro': 'Alternative rook route: Black uses active rook checks. The king must '
                                    'stay close enough to protect the interposition.',
                           'steps': [{'san': 'Rb1',
                                      'purpose': 'Choose the alternate rook route.',
                                      'explanation': 'White moves the rook from c1 to b1, preparing a '
                                                     'different bridge route.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Ra4',
                                      'purpose': 'Black uses the rook to give lateral counterplay.',
                                      'explanation': 'Black moves the rook from a2 to a4, creating lateral '
                                                     'pressure.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Rd1+',
                                      'purpose': 'Give check and gain time for the king.',
                                      'explanation': 'White checks with Rd1+ and gains time to bring the '
                                                     'king forward.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Ke6',
                                      'purpose': 'Black centralizes the king.',
                                      'explanation': 'Black moves to e6, choosing the central defensive '
                                                     'route.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kc7',
                                      'purpose': 'Advance the king toward the pawn.',
                                      'explanation': 'White’s king advances to c7, supporting the b-pawn.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Rc4+',
                                      'purpose': 'Black gives a rook check from the c-file.',
                                      'explanation': 'Black moves the rook to c4 with check, testing the '
                                                     'king’s route.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kb6',
                                      'purpose': 'Keep the king near the pawn and the bridge squares.',
                                      'explanation': 'White moves to b6, staying close to the pawn and '
                                                     'preparing to block the b-file.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Rb4+',
                                      'purpose': 'Black continues checking; White must keep the rook ready '
                                                 'to interpose.',
                                      'explanation': 'Black checks from b4. White must use the rook as a '
                                                     'shield; the principle remains the same.',
                                      'highlights': {},
                                      'arrows': []}]}],
  'prompt_x_standard': 'Complete main line and defensive variation with a move-by-move explanation for every '
                       'move.'},
 {'id': 9,
  'module': 'Rook Endgames',
  'title': 'Philidor Defence',
  'level': 'Advanced',
  'player': 'b',
  'fen': '4k3/R7/1r6/4PK2/8/8/8/8 b - - 0 1',
  'objective': 'Apply the two phases of the Philidor defence: hold the sixth rank while the pawn is on the '
               'fifth, then use rear checks after it advances.',
  'lesson': 'Black is defending a rook ending with the white pawn already on e5. The rook must remain active '
            'and prevent the white king from supporting the pawn’s advance. In the model line, ...Rc6 keeps '
            'the rook active; after White advances e6, Black switches to checks from behind. The repeated '
            'rook checks stop the white king from sheltering the pawn. The point is the transition from '
            'sixth-rank control to rear checking.',
  'task': 'Find the rook placement that keeps the white king away from the pawn. After White advances e6, '
          'switch to rear checks and follow the king until the checks repeat.',
  'strategic_idea': 'The Philidor defence relies on rook activity: sixth-rank control first, rear checks '
                    'after the pawn advances.',
  'best_move_summary': '1...Rc6! keeps the rook active and prepares the switch to checking from behind once '
                       'the pawn advances.',
  'opponent_responses_and_alternatives': 'White can advance e6 or improve the rook. Black’s king retreat '
                                         '...Kf8 is another resilient defensive route, while the main line '
                                         'demonstrates the rook-checking phase.',
  'conclusion': 'Do not leave the rook passive. Control the sixth rank while possible; when the pawn '
                'advances, use checks from behind to prevent the enemy king from sheltering it.',
  'sample_answer': 'Black plays ...Rc6, then after e6 switches to ...Rc1 and gives repeated rook checks. The '
                   'white king cannot escape the checking net, so Black holds the draw.',
  'sample_explanation': 'The rook is active throughout. It first contests the sixth rank, then moves behind '
                        'the advanced pawn and checks along files and ranks. The white king cannot support '
                        'the pawn without exposing itself to checks.',
  'board_cues': {'highlights': {'e8': 'cue-enemy', 'b6': 'cue-key', 'e5': 'cue-target', 'f5': 'cue-king'},
                 'arrows': [{'from': 'b6', 'to': 'c6', 'color': '#16834a'}]},
  'solution_steps': [{'san': 'Rc6',
                      'purpose': 'Establish the sixth-rank barrier.',
                      'explanation': 'Black moves the rook from b6 to c6. The rook now controls the sixth '
                                     "rank and restricts the white king's progress. The pawn is still on e5, "
                                     'so this is the correct phase of the Philidor defence.',
                      'highlights': {'c6': 'cue-key', 'e5': 'cue-target'},
                      'arrows': [{'from': 'b6', 'to': 'c6', 'color': '#16834a'}]},
                     {'san': 'e6',
                      'purpose': 'White crosses the sixth-rank barrier.',
                      'explanation': 'White advances the pawn from e5 to e6. This is the critical change in '
                                     'the position. Black must now stop relying on the sixth-rank barrier '
                                     'and prepare rear checks.',
                      'highlights': {'e6': 'cue-warn'},
                      'arrows': [{'from': 'e5', 'to': 'e6', 'color': '#16834a'}]},
                     {'san': 'Rc1',
                      'purpose': 'Move the rook behind the passed pawn.',
                      'explanation': 'Black moves the rook to c1. This prepares to give checks from behind '
                                     'the pawn. The defensive plan has changed: Black now relies on rook '
                                     'activity rather than the sixth-rank barrier.',
                      'highlights': {'c1': 'cue-key', 'e6': 'cue-target'},
                      'arrows': [{'from': 'c6', 'to': 'c1', 'color': '#c2410c'}]},
                     {'san': 'Kf6',
                      'purpose': 'White brings the king closer to the pawn.',
                      'explanation': "White's king advances in an attempt to support the passed pawn. Black "
                                     "must now use the rook's checking distance to keep the king from "
                                     'consolidating.',
                      'highlights': {'f6': 'cue-king'},
                      'arrows': [{'from': 'f5', 'to': 'f6', 'color': '#16834a'}]},
                     {'san': 'Rf1+',
                      'purpose': 'Give the first rear check.',
                      'explanation': 'Black checks along the f-file. The rook is behind the pawn and can use '
                                     'its long-range movement to keep the white king under pressure.',
                      'highlights': {'f1': 'cue-key', 'f6': 'cue-warn'},
                      'arrows': [{'from': 'c1', 'to': 'f1', 'color': '#c2410c'}]},
                     {'san': 'Ke5',
                      'purpose': 'White moves out of check.',
                      'explanation': "White's king steps toward the pawn. However, it remains exposed to "
                                     'further rook checks and has not secured a stable position from which '
                                     'to support promotion.',
                      'highlights': {'e5': 'cue-king'},
                      'arrows': [{'from': 'f6', 'to': 'e5', 'color': '#16834a'}]},
                     {'san': 'Re1+',
                      'purpose': 'Continue checking from behind.',
                      'explanation': 'Black shifts the rook to the e-file and checks the white king. The '
                                     "rook keeps its distance and continues to interfere with the king's "
                                     'attempt to support the pawn.',
                      'highlights': {'e1': 'cue-key'},
                      'arrows': [{'from': 'f1', 'to': 'e1', 'color': '#c2410c'}]},
                     {'san': 'Kd6',
                      'purpose': 'White tries to escape the checking sequence.',
                      'explanation': 'White moves the king to d6. Black must continue using checks rather '
                                     'than allow the king to settle beside the passed pawn.',
                      'highlights': {'d6': 'cue-king'},
                      'arrows': [{'from': 'e5', 'to': 'd6', 'color': '#16834a'}]},
                     {'san': 'Rd1+',
                      'purpose': 'Continue checking along the d-file.',
                      'explanation': 'Black moves the rook to d1 and checks the king along the d-file. The '
                                     'rook continues to use its long-range checking ability to prevent White '
                                     'from consolidating.',
                      'highlights': {'d1': 'cue-key'},
                      'arrows': [{'from': 'e1', 'to': 'd1', 'color': '#c2410c'}]},
                     {'san': 'Ke5',
                      'purpose': 'White steps back toward the pawn.',
                      'explanation': 'White returns the king to e5. The king is still exposed to checks, and '
                                     'Black can continue the rear-checking method.',
                      'highlights': {'e5': 'cue-king'},
                      'arrows': [{'from': 'd6', 'to': 'e5', 'color': '#16834a'}]},
                     {'san': 'Re1+',
                      'purpose': 'Maintain checking activity.',
                      'explanation': 'Black returns the rook to e1 with check. The repeated checks '
                                     'illustrate the central defensive idea: do not allow the attacking king '
                                     'to find a safe shelter and support the passed pawn.',
                      'highlights': {'e1': 'cue-key'},
                      'arrows': [{'from': 'd1', 'to': 'e1', 'color': '#c2410c'}]}],
  'solution_intro': 'Main line: Black changes from sixth-rank control to rear checks after e6.',
  'solution_variations': [{'id': 'main',
                           'label': 'Main line',
                           'intro': 'Main line: Black changes from sixth-rank control to rear checks after '
                                    'e6.',
                           'steps': [{'san': 'Rc6',
                                      'purpose': 'Establish the sixth-rank barrier.',
                                      'explanation': 'Black moves the rook from b6 to c6. The rook now '
                                                     "controls the sixth rank and restricts the white king's "
                                                     'progress. The pawn is still on e5, so this is the '
                                                     'correct phase of the Philidor defence.',
                                      'highlights': {'c6': 'cue-key', 'e5': 'cue-target'},
                                      'arrows': [{'from': 'b6', 'to': 'c6', 'color': '#16834a'}]},
                                     {'san': 'e6',
                                      'purpose': 'White crosses the sixth-rank barrier.',
                                      'explanation': 'White advances the pawn from e5 to e6. This is the '
                                                     'critical change in the position. Black must now stop '
                                                     'relying on the sixth-rank barrier and prepare rear '
                                                     'checks.',
                                      'highlights': {'e6': 'cue-warn'},
                                      'arrows': [{'from': 'e5', 'to': 'e6', 'color': '#16834a'}]},
                                     {'san': 'Rc1',
                                      'purpose': 'Move the rook behind the passed pawn.',
                                      'explanation': 'Black moves the rook to c1. This prepares to give '
                                                     'checks from behind the pawn. The defensive plan has '
                                                     'changed: Black now relies on rook activity rather than '
                                                     'the sixth-rank barrier.',
                                      'highlights': {'c1': 'cue-key', 'e6': 'cue-target'},
                                      'arrows': [{'from': 'c6', 'to': 'c1', 'color': '#c2410c'}]},
                                     {'san': 'Kf6',
                                      'purpose': 'White brings the king closer to the pawn.',
                                      'explanation': "White's king advances in an attempt to support the "
                                                     "passed pawn. Black must now use the rook's checking "
                                                     'distance to keep the king from consolidating.',
                                      'highlights': {'f6': 'cue-king'},
                                      'arrows': [{'from': 'f5', 'to': 'f6', 'color': '#16834a'}]},
                                     {'san': 'Rf1+',
                                      'purpose': 'Give the first rear check.',
                                      'explanation': 'Black checks along the f-file. The rook is behind the '
                                                     'pawn and can use its long-range movement to keep the '
                                                     'white king under pressure.',
                                      'highlights': {'f1': 'cue-key', 'f6': 'cue-warn'},
                                      'arrows': [{'from': 'c1', 'to': 'f1', 'color': '#c2410c'}]},
                                     {'san': 'Ke5',
                                      'purpose': 'White moves out of check.',
                                      'explanation': "White's king steps toward the pawn. However, it "
                                                     'remains exposed to further rook checks and has not '
                                                     'secured a stable position from which to support '
                                                     'promotion.',
                                      'highlights': {'e5': 'cue-king'},
                                      'arrows': [{'from': 'f6', 'to': 'e5', 'color': '#16834a'}]},
                                     {'san': 'Re1+',
                                      'purpose': 'Continue checking from behind.',
                                      'explanation': 'Black shifts the rook to the e-file and checks the '
                                                     'white king. The rook keeps its distance and continues '
                                                     "to interfere with the king's attempt to support the "
                                                     'pawn.',
                                      'highlights': {'e1': 'cue-key'},
                                      'arrows': [{'from': 'f1', 'to': 'e1', 'color': '#c2410c'}]},
                                     {'san': 'Kd6',
                                      'purpose': 'White tries to escape the checking sequence.',
                                      'explanation': 'White moves the king to d6. Black must continue using '
                                                     'checks rather than allow the king to settle beside the '
                                                     'passed pawn.',
                                      'highlights': {'d6': 'cue-king'},
                                      'arrows': [{'from': 'e5', 'to': 'd6', 'color': '#16834a'}]},
                                     {'san': 'Rd1+',
                                      'purpose': 'Continue checking along the d-file.',
                                      'explanation': 'Black moves the rook to d1 and checks the king along '
                                                     'the d-file. The rook continues to use its long-range '
                                                     'checking ability to prevent White from consolidating.',
                                      'highlights': {'d1': 'cue-key'},
                                      'arrows': [{'from': 'e1', 'to': 'd1', 'color': '#c2410c'}]},
                                     {'san': 'Ke5',
                                      'purpose': 'White steps back toward the pawn.',
                                      'explanation': 'White returns the king to e5. The king is still '
                                                     'exposed to checks, and Black can continue the '
                                                     'rear-checking method.',
                                      'highlights': {'e5': 'cue-king'},
                                      'arrows': [{'from': 'd6', 'to': 'e5', 'color': '#16834a'}]},
                                     {'san': 'Re1+',
                                      'purpose': 'Maintain checking activity.',
                                      'explanation': 'Black returns the rook to e1 with check. The repeated '
                                                     'checks illustrate the central defensive idea: do not '
                                                     'allow the attacking king to find a safe shelter and '
                                                     'support the passed pawn.',
                                      'highlights': {'e1': 'cue-key'},
                                      'arrows': [{'from': 'd1', 'to': 'e1', 'color': '#c2410c'}]}]},
                          {'id': 'defence',
                           'label': 'Defensive variation',
                           'intro': 'Defensive variation: Black keeps the king active and uses the rook from '
                                    'the side to maintain the draw.',
                           'steps': [{'san': 'Kf8',
                                      'purpose': 'Keep the king near the defence.',
                                      'explanation': 'Black moves the king from e8 to f8, a resilient '
                                                     'defensive choice.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Rd7',
                                      'purpose': 'White improves the rook and tries to support the pawn.',
                                      'explanation': 'White moves the rook from a7 to d7, trying to improve '
                                                     'its position and support the pawn.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Rh6',
                                      'purpose': 'Use the rook actively from the side.',
                                      'explanation': 'Black moves the rook to h6, staying active and keeping '
                                                     'checking possibilities.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Rd6',
                                      'purpose': 'White keeps the rook active.',
                                      'explanation': 'White shifts the rook to d6.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Rh2',
                                      'purpose': 'Black’s rook penetrates to the second rank.',
                                      'explanation': 'Black penetrates to h2, targeting the second rank and '
                                                     'maintaining counterplay.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Ke6',
                                      'purpose': 'White’s king advances, trying to support the passer.',
                                      'explanation': 'White moves the king from f5 to e6 to support the '
                                                     'pawn.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Ke8',
                                      'purpose': 'Black centralizes the king and maintains the blockade.',
                                      'explanation': 'Black’s king moves to e8, keeping the pawn under '
                                                     'control.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kd5',
                                      'purpose': 'White’s king continues, but Black retains rook activity.',
                                      'explanation': 'White centralizes to d5; the position remains a '
                                                     'defensive rook ending rather than a forced win.',
                                      'highlights': {},
                                      'arrows': []}]}],
  'prompt_x_standard': 'Complete main line and defensive variation with a move-by-move explanation for every '
                       'move.'},
 {'id': 10,
  'module': 'Rook Endgames',
  'title': 'Vancura Defence',
  'level': 'Advanced',
  'player': 'w',
  'fen': 'R7/6k1/P4r2/8/3K4/8/8/8 w - - 0 1',
  'objective': 'Use the Vancura defensive setup: lateral rook checks and side attacks against a rook pawn '
               'prevent the enemy king from supporting promotion.',
  'lesson': 'The defending rook belongs on the sixth rank, where it can check the king laterally and attack '
            'the rook pawn from the side. The white king tries to approach, but every step gives Black a '
            'chance to check from the side or return to the sixth rank. Black does not need to chase the '
            'pawn from behind; the rook’s lateral activity keeps the king away from the promotion square.',
  'task': 'Watch how Black alternates between checks and the sixth-rank barrier. Identify why White cannot '
          'shelter the king beside the a-pawn.',
  'strategic_idea': 'In the Vancura defence, the rook attacks the rook pawn laterally and checks the king '
                    'from the side, preventing king support.',
  'best_move_summary': 'The position is drawn with accurate defence. Black’s rook must stay active on the '
                       'sixth rank and use lateral checks rather than passive blocking.',
  'opponent_responses_and_alternatives': 'White can try the king approach or start with Ra7+. Black’s '
                                         '...Rf5+ and ...Rf6 cycle is the key defensive mechanism.',
  'conclusion': 'A rook pawn is not automatically dangerous. The Vancura rook stays active on the sixth '
                'rank, attacks from the side, and checks the king away from the pawn.',
  'sample_answer': 'Black uses ...Rf5+ and ...Rf6 to keep checking from the side. When White’s king '
                   'approaches, the rook returns to the sixth rank and prevents the king from supporting the '
                   'a-pawn.',
  'sample_explanation': 'The defender’s rook does not stand passively behind the pawn. It operates '
                        'laterally, checking the king and attacking the pawn’s route. This prevents White '
                        'from coordinating king and pawn.',
  'board_cues': {'highlights': {'a6': 'cue-target', 'a8': 'cue-king', 'f6': 'cue-enemy', 'g7': 'cue-enemy'},
                 'arrows': [{'from': 'f6', 'to': 'f5', 'color': '#c2410c'}]},
  'solution_steps': [{'san': 'Kd5',
                      'purpose': 'Bring the king closer to the passed pawn.',
                      'explanation': 'White moves the king from d4 to d5, beginning the attempt to support '
                                     'the a-pawn. Black must prevent the king from approaching without '
                                     'interference.',
                      'highlights': {'d5': 'cue-key', 'a6': 'cue-target'},
                      'arrows': [{'from': 'd4', 'to': 'd5', 'color': '#16834a'}]},
                     {'san': 'Rf5+',
                      'purpose': 'Give a lateral check from the side.',
                      'explanation': 'Black moves the rook from f6 to f5 and checks along the fifth rank. '
                                     "The check interrupts White's king approach and demonstrates the "
                                     'central Vancura idea: use the rook actively from the side.',
                      'highlights': {'f5': 'cue-enemy', 'd5': 'cue-warn'},
                      'arrows': [{'from': 'f6', 'to': 'f5', 'color': '#c2410c'}]},
                     {'san': 'Kc4',
                      'purpose': 'Move out of check and continue approaching.',
                      'explanation': 'White moves the king to c4. The king remains on the queenside, but '
                                     "Black's rook is ready to resume pressure against the pawn.",
                      'highlights': {'c4': 'cue-key'},
                      'arrows': [{'from': 'd5', 'to': 'c4', 'color': '#16834a'}]},
                     {'san': 'Rf6',
                      'purpose': 'Return to the sixth rank and attack the pawn.',
                      'explanation': 'Black returns the rook to f6. From this rank, the rook attacks the '
                                     'a6-pawn horizontally and retains the ability to give further lateral '
                                     'checks.',
                      'highlights': {'f6': 'cue-enemy', 'a6': 'cue-warn'},
                      'arrows': [{'from': 'f5', 'to': 'f6', 'color': '#c2410c'}]},
                     {'san': 'Kb5',
                      'purpose': 'White continues bringing the king forward.',
                      'explanation': 'White moves the king from c4 to b5. The attacking king is getting '
                                     'closer, but Black still has an active rook that can interrupt its '
                                     'progress.',
                      'highlights': {'b5': 'cue-key'},
                      'arrows': [{'from': 'c4', 'to': 'b5', 'color': '#16834a'}]},
                     {'san': 'Rf5+',
                      'purpose': 'Use another lateral check.',
                      'explanation': 'Black checks again from f5. The rook changes its rank to attack the '
                                     'king from the side and prevent White from calmly supporting the pawn.',
                      'highlights': {'f5': 'cue-enemy'},
                      'arrows': [{'from': 'f6', 'to': 'f5', 'color': '#c2410c'}]},
                     {'san': 'Kc6',
                      'purpose': 'White moves out of check and advances.',
                      'explanation': 'White moves the king to c6. The king is closer to the pawn, but Black '
                                     "can continue using the rook's lateral checking activity.",
                      'highlights': {'c6': 'cue-key'},
                      'arrows': [{'from': 'b5', 'to': 'c6', 'color': '#16834a'}]},
                     {'san': 'Rf6+',
                      'purpose': 'Continue checking from the sixth rank.',
                      'explanation': 'Black returns to f6 with check. The rook uses its horizontal range to '
                                     'interrupt the king and maintain pressure against the passed pawn.',
                      'highlights': {'f6': 'cue-enemy'},
                      'arrows': [{'from': 'f5', 'to': 'f6', 'color': '#c2410c'}]},
                     {'san': 'Kb7',
                      'purpose': 'White tries to support the pawn from the side.',
                      'explanation': 'White moves the king to b7, approaching the promotion area. Black must '
                                     'continue to use the rook actively rather than allow the king to settle '
                                     'beside the pawn.',
                      'highlights': {'b7': 'cue-key'},
                      'arrows': [{'from': 'c6', 'to': 'b7', 'color': '#16834a'}]},
                     {'san': 'Rf7+',
                      'purpose': 'Give another lateral check from the seventh rank.',
                      'explanation': 'Black moves the rook to f7 and checks along the seventh rank. The rook '
                                     "continues to use lateral checks to disrupt White's king coordination.",
                      'highlights': {'f7': 'cue-enemy'},
                      'arrows': [{'from': 'f6', 'to': 'f7', 'color': '#c2410c'}]}],
  'solution_intro': 'Main line: Black uses lateral checks and the sixth-rank barrier to hold the draw.',
  'solution_variations': [{'id': 'main',
                           'label': 'Main line',
                           'intro': 'Main line: Black uses lateral checks and the sixth-rank barrier to hold '
                                    'the draw.',
                           'steps': [{'san': 'Kd5',
                                      'purpose': 'Bring the king closer to the passed pawn.',
                                      'explanation': 'White moves the king from d4 to d5, beginning the '
                                                     'attempt to support the a-pawn. Black must prevent the '
                                                     'king from approaching without interference.',
                                      'highlights': {'d5': 'cue-key', 'a6': 'cue-target'},
                                      'arrows': [{'from': 'd4', 'to': 'd5', 'color': '#16834a'}]},
                                     {'san': 'Rf5+',
                                      'purpose': 'Give a lateral check from the side.',
                                      'explanation': 'Black moves the rook from f6 to f5 and checks along '
                                                     "the fifth rank. The check interrupts White's king "
                                                     'approach and demonstrates the central Vancura idea: '
                                                     'use the rook actively from the side.',
                                      'highlights': {'f5': 'cue-enemy', 'd5': 'cue-warn'},
                                      'arrows': [{'from': 'f6', 'to': 'f5', 'color': '#c2410c'}]},
                                     {'san': 'Kc4',
                                      'purpose': 'Move out of check and continue approaching.',
                                      'explanation': 'White moves the king to c4. The king remains on the '
                                                     "queenside, but Black's rook is ready to resume "
                                                     'pressure against the pawn.',
                                      'highlights': {'c4': 'cue-key'},
                                      'arrows': [{'from': 'd5', 'to': 'c4', 'color': '#16834a'}]},
                                     {'san': 'Rf6',
                                      'purpose': 'Return to the sixth rank and attack the pawn.',
                                      'explanation': 'Black returns the rook to f6. From this rank, the rook '
                                                     'attacks the a6-pawn horizontally and retains the '
                                                     'ability to give further lateral checks.',
                                      'highlights': {'f6': 'cue-enemy', 'a6': 'cue-warn'},
                                      'arrows': [{'from': 'f5', 'to': 'f6', 'color': '#c2410c'}]},
                                     {'san': 'Kb5',
                                      'purpose': 'White continues bringing the king forward.',
                                      'explanation': 'White moves the king from c4 to b5. The attacking king '
                                                     'is getting closer, but Black still has an active rook '
                                                     'that can interrupt its progress.',
                                      'highlights': {'b5': 'cue-key'},
                                      'arrows': [{'from': 'c4', 'to': 'b5', 'color': '#16834a'}]},
                                     {'san': 'Rf5+',
                                      'purpose': 'Use another lateral check.',
                                      'explanation': 'Black checks again from f5. The rook changes its rank '
                                                     'to attack the king from the side and prevent White '
                                                     'from calmly supporting the pawn.',
                                      'highlights': {'f5': 'cue-enemy'},
                                      'arrows': [{'from': 'f6', 'to': 'f5', 'color': '#c2410c'}]},
                                     {'san': 'Kc6',
                                      'purpose': 'White moves out of check and advances.',
                                      'explanation': 'White moves the king to c6. The king is closer to the '
                                                     "pawn, but Black can continue using the rook's lateral "
                                                     'checking activity.',
                                      'highlights': {'c6': 'cue-key'},
                                      'arrows': [{'from': 'b5', 'to': 'c6', 'color': '#16834a'}]},
                                     {'san': 'Rf6+',
                                      'purpose': 'Continue checking from the sixth rank.',
                                      'explanation': 'Black returns to f6 with check. The rook uses its '
                                                     'horizontal range to interrupt the king and maintain '
                                                     'pressure against the passed pawn.',
                                      'highlights': {'f6': 'cue-enemy'},
                                      'arrows': [{'from': 'f5', 'to': 'f6', 'color': '#c2410c'}]},
                                     {'san': 'Kb7',
                                      'purpose': 'White tries to support the pawn from the side.',
                                      'explanation': 'White moves the king to b7, approaching the promotion '
                                                     'area. Black must continue to use the rook actively '
                                                     'rather than allow the king to settle beside the pawn.',
                                      'highlights': {'b7': 'cue-key'},
                                      'arrows': [{'from': 'c6', 'to': 'b7', 'color': '#16834a'}]},
                                     {'san': 'Rf7+',
                                      'purpose': 'Give another lateral check from the seventh rank.',
                                      'explanation': 'Black moves the rook to f7 and checks along the '
                                                     'seventh rank. The rook continues to use lateral checks '
                                                     "to disrupt White's king coordination.",
                                      'highlights': {'f7': 'cue-enemy'},
                                      'arrows': [{'from': 'f6', 'to': 'f7', 'color': '#c2410c'}]}]},
                          {'id': 'defence',
                           'label': 'Defensive variation',
                           'intro': 'Alternative attempt: White starts with Ra7+. Black answers with active '
                                    'rook checks and returns to the sixth rank.',
                           'steps': [{'san': 'Ra7+',
                                      'purpose': 'Give check to improve the rook’s activity.',
                                      'explanation': 'White moves the rook from a8 to a7 with check along '
                                                     'the seventh rank.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kg6',
                                      'purpose': 'Black steps away from check.',
                                      'explanation': 'Black moves the king from g7 to g6.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kc4',
                                      'purpose': 'White’s king approaches the queenside.',
                                      'explanation': 'White approaches with the king from d4 to c4.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Rf4+',
                                      'purpose': 'Black uses a lateral rook check.',
                                      'explanation': 'Black moves the rook from f6 to f4 with check along '
                                                     'the fourth rank.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kd5',
                                      'purpose': 'White moves the king out of check.',
                                      'explanation': 'White moves the king to d5 to escape the check.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Rf6',
                                      'purpose': 'Black returns the rook to the sixth rank.',
                                      'explanation': 'Black returns the rook to f6, preserving lateral '
                                                     'control.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kd4',
                                      'purpose': 'White tries another route toward the pawn.',
                                      'explanation': 'White steps to d4 and tries to improve the king’s '
                                                     'route.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Rb6',
                                      'purpose': 'Black shifts the rook laterally to maintain the barrier.',
                                      'explanation': 'Black shifts to b6, maintaining rook activity and '
                                                     'preventing the king from supporting the passer.',
                                      'highlights': {},
                                      'arrows': []}]}],
  'prompt_x_standard': 'Complete main line and defensive variation with a move-by-move explanation for every '
                       'move.'},
 {'id': 11,
  'module': 'Rook Endgames',
  'title': 'Rook Cut-Off',
  'level': 'Intermediate',
  'player': 'w',
  'fen': '8/7p/4k3/4p3/R7/4P3/8/6K1 w - - 0 1',
  'objective': 'Cut off the enemy king with an active rook, remove a kingside target, and use the king to '
               'support the conversion.',
  'lesson': 'White’s rook can cross to the h-file and attack the h7-pawn. The rook’s activity matters more '
            'than immediately centralizing the king. After Rh4, Black’s king approaches, but White can take '
            'h7 and retreat before the king can capture the rook. This creates a concrete target and keeps '
            'Black’s king tied to the rook. White then brings the king into the game.',
  'task': 'Find the rook route to the h-pawn. After capturing h7, notice why the rook must retreat '
          'immediately and how the king supports the rook’s activity.',
  'strategic_idea': 'Use the rook to cut off and attack targets; keep it active while bringing the king '
                    'closer.',
  'best_move_summary': '1.Rh4! is the most forcing practical move: it targets h7 and restricts Black’s king.',
  'opponent_responses_and_alternatives': 'Black can approach with ...Kf6 or try to create counterplay with '
                                         '...h6 and ...e4. White must keep the rook mobile and avoid '
                                         'allowing the king to trap it.',
  'conclusion': 'Rook activity creates targets and restricts the enemy king. Capture only when the rook has '
                'a safe retreat; then bring your king closer.',
  'sample_answer': 'White plays 1.Rh4!, then after ...Kf6 captures h7 with Rxh7. When Black approaches with '
                   '...Kg6, White retreats the rook to h4 before it can be trapped.',
  'sample_explanation': 'The rook travels across the fourth rank and attacks h7. The capture is safe because '
                        'the rook can return to h4 before Black’s king can reach it. White has won a pawn '
                        'and restricted the defending king.',
  'board_cues': {'highlights': {'a4': 'cue-key', 'e6': 'cue-enemy', 'e5': 'cue-warn', 'e3': 'cue-target'},
                 'arrows': [{'from': 'a4', 'to': 'a5', 'color': '#16834a'}]},
  'solution_steps': [{'san': 'Rh4',
                      'purpose': 'Activate the rook and attack the h-pawn.',
                      'explanation': 'The rook moves from a4 to h4 along the fourth rank. It targets the '
                                     'h7-pawn and restricts Black’s king.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'Kf6',
                      'purpose': 'Black approaches the rook.',
                      'explanation': 'Black moves from e6 to f6, approaching the rook and trying to defend '
                                     'the kingside.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'Rxh7',
                      'purpose': 'Capture the h7-pawn while the rook has a safe retreat.',
                      'explanation': 'The rook moves from h4 to h7 and captures the pawn. The rook is '
                                     'temporarily exposed, so White must calculate the retreat.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'Kg6',
                      'purpose': 'Black moves closer and attacks the rook.',
                      'explanation': 'Black moves from f6 to g6, attacking the rook on h7.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'Rh4',
                      'purpose': 'Retreat before the king can trap the rook.',
                      'explanation': 'The rook returns to h4 before Black can capture it. White has won the '
                                     'h7-pawn and kept the rook active.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'Kf5',
                      'purpose': 'Black centralizes the king.',
                      'explanation': 'Black moves to f5, centralizing and looking for counterplay.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'Kg2',
                      'purpose': 'Bring the white king into the game.',
                      'explanation': 'White’s king moves from g1 to g2 and joins the endgame.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'e4',
                      'purpose': 'Black creates central counterplay.',
                      'explanation': 'Black advances the e-pawn with counterplay; White must continue to use '
                                     'the rook actively.',
                      'highlights': {},
                      'arrows': []}],
  'solution_intro': 'Main line: the rook attacks and captures h7, then retreats before Black can trap it.',
  'solution_variations': [{'id': 'main',
                           'label': 'Main line',
                           'intro': 'Main line: the rook attacks and captures h7, then retreats before Black '
                                    'can trap it.',
                           'steps': [{'san': 'Rh4',
                                      'purpose': 'Activate the rook and attack the h-pawn.',
                                      'explanation': 'The rook moves from a4 to h4 along the fourth rank. It '
                                                     'targets the h7-pawn and restricts Black’s king.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kf6',
                                      'purpose': 'Black approaches the rook.',
                                      'explanation': 'Black moves from e6 to f6, approaching the rook and '
                                                     'trying to defend the kingside.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Rxh7',
                                      'purpose': 'Capture the h7-pawn while the rook has a safe retreat.',
                                      'explanation': 'The rook moves from h4 to h7 and captures the pawn. '
                                                     'The rook is temporarily exposed, so White must '
                                                     'calculate the retreat.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kg6',
                                      'purpose': 'Black moves closer and attacks the rook.',
                                      'explanation': 'Black moves from f6 to g6, attacking the rook on h7.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Rh4',
                                      'purpose': 'Retreat before the king can trap the rook.',
                                      'explanation': 'The rook returns to h4 before Black can capture it. '
                                                     'White has won the h7-pawn and kept the rook active.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kf5',
                                      'purpose': 'Black centralizes the king.',
                                      'explanation': 'Black moves to f5, centralizing and looking for '
                                                     'counterplay.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kg2',
                                      'purpose': 'Bring the white king into the game.',
                                      'explanation': 'White’s king moves from g1 to g2 and joins the '
                                                     'endgame.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'e4',
                                      'purpose': 'Black creates central counterplay.',
                                      'explanation': 'Black advances the e-pawn with counterplay; White must '
                                                     'continue to use the rook actively.',
                                      'highlights': {},
                                      'arrows': []}]},
                          {'id': 'defence',
                           'label': 'Defensive variation',
                           'intro': 'Alternative plan: White centralizes the king first, then brings the '
                                    'rook across to restrict Black.',
                           'steps': [{'san': 'Kf2',
                                      'purpose': 'Activate the king first.',
                                      'explanation': 'White centralizes the king from g1 to f2.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kf5',
                                      'purpose': 'Black centralizes.',
                                      'explanation': 'Black moves to f5 and contests central squares.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Rh4',
                                      'purpose': 'Bring the rook across to restrict the kingside.',
                                      'explanation': 'White shifts the rook from a4 to h4, cutting across '
                                                     'the fourth rank.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kg6',
                                      'purpose': 'Black approaches the rook.',
                                      'explanation': 'Black approaches with the king and challenges the '
                                                     'rook’s access to h-pawns.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Rh3',
                                      'purpose': 'Keep the rook active and avoid a trap.',
                                      'explanation': 'White moves the rook to h3, keeping it active and '
                                                     'avoiding a passive defence.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'h6',
                                      'purpose': 'Black creates luft and counterplay.',
                                      'explanation': 'Black advances the h-pawn to h6, creating luft and '
                                                     'counterplay.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kf3',
                                      'purpose': 'Improve the king while retaining rook activity.',
                                      'explanation': 'White’s king moves to f3 and supports the rook.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kg7',
                                      'purpose': 'Black keeps the king active.',
                                      'explanation': 'Black’s king stays active; the position remains a '
                                                     'rook-and-pawn struggle.',
                                      'highlights': {},
                                      'arrows': []}]}],
  'prompt_x_standard': 'Complete main line and defensive variation with a move-by-move explanation for every '
                       'move.'},
 {'id': 12,
  'module': 'Rook Endgames',
  'title': 'Rook on Seventh',
  'level': 'Intermediate',
  'player': 'w',
  'fen': '4k3/Rp5p/8/8/8/8/8/6K1 w - - 0 1',
  'objective': 'Use the rook on the seventh rank to win targets, restrict the enemy king, and coordinate the '
               'king without letting the rook become passive.',
  'lesson': 'The rook on a7 attacks the b7-pawn and restricts Black’s king. After Rxb7, White should keep '
            'the rook active and bring the king toward the centre. Black can advance ...h6 or keep the king '
            'active with ...Kd8. The rook’s value is not just the pawn it captures: its seventh-rank '
            'placement limits Black’s king and creates further targets.',
  'task': 'Capture the b7-pawn with the rook. Then bring your king closer while keeping the rook on the '
          'seventh rank. Explain why the rook should remain active rather than retreat to defend passively.',
  'strategic_idea': 'A rook on the seventh rank attacks pawns, cuts off the king, and creates targets while '
                    'the king joins the fight.',
  'best_move_summary': '1.Rxb7! wins the b7-pawn and keeps the rook active on the seventh rank.',
  'opponent_responses_and_alternatives': 'Black can try ...h6 or ...Kd8. White should continue to use the '
                                         'seventh rank and improve the king, not make unnecessary rook '
                                         'manoeuvres.',
  'conclusion': 'The seventh rank is powerful because it attacks pawns and restricts the enemy king. Keep '
                'the rook active and bring the king into the endgame.',
  'sample_answer': 'White plays 1.Rxb7!, then brings the king toward the centre with Kh2 and Kg3 while the '
                   'rook remains active. The rook later shifts to h7 to target the remaining pawn.',
  'sample_explanation': 'The rook captures b7 but stays on the seventh rank. White’s king approaches while '
                        'the rook keeps Black’s king restricted. The rook can then switch files to attack '
                        'h7.',
  'board_cues': {'highlights': {'a7': 'cue-key', 'b7': 'cue-target', 'h7': 'cue-warn', 'e8': 'cue-enemy'},
                 'arrows': [{'from': 'a7', 'to': 'b7', 'color': '#16834a'}]},
  'solution_steps': [{'san': 'Rxb7',
                      'purpose': 'Capture the b7-pawn while staying on the seventh rank.',
                      'explanation': 'The rook moves from a7 to b7 and captures the b7-pawn. It remains on '
                                     'the seventh rank and restricts Black.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'h6',
                      'purpose': 'Black advances the h-pawn to create counterplay.',
                      'explanation': 'Black advances h7-h6, creating luft and a potential target.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'Kh2',
                      'purpose': 'Improve the king and keep the rook active.',
                      'explanation': 'White’s king moves from g1 to h2, improving its position while the '
                                     'rook remains active.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'Kd8',
                      'purpose': 'Black approaches the rook and tries to reduce its influence.',
                      'explanation': 'Black’s king moves from e8 to d8 and approaches the seventh rank.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'Kg3',
                      'purpose': 'Bring the king closer to the action.',
                      'explanation': 'White centralizes the king on g3, supporting the rook.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'Kc8',
                      'purpose': 'Black continues to approach.',
                      'explanation': 'Black moves to c8 and continues to challenge the rook’s activity.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'Rh7',
                      'purpose': 'Shift the rook to attack the h-pawn.',
                      'explanation': 'The rook moves from b7 to h7, attacking the remaining h-pawn and '
                                     'staying on the seventh rank.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'Kd8',
                      'purpose': 'Black keeps the king active.',
                      'explanation': 'Black returns to d8; White keeps the rook active and the king '
                                     'improving.',
                      'highlights': {},
                      'arrows': []}],
  'solution_intro': 'Main line: capture on b7, improve the king, and switch the rook across the seventh '
                    'rank.',
  'solution_variations': [{'id': 'main',
                           'label': 'Main line',
                           'intro': 'Main line: capture on b7, improve the king, and switch the rook across '
                                    'the seventh rank.',
                           'steps': [{'san': 'Rxb7',
                                      'purpose': 'Capture the b7-pawn while staying on the seventh rank.',
                                      'explanation': 'The rook moves from a7 to b7 and captures the b7-pawn. '
                                                     'It remains on the seventh rank and restricts Black.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'h6',
                                      'purpose': 'Black advances the h-pawn to create counterplay.',
                                      'explanation': 'Black advances h7-h6, creating luft and a potential '
                                                     'target.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kh2',
                                      'purpose': 'Improve the king and keep the rook active.',
                                      'explanation': 'White’s king moves from g1 to h2, improving its '
                                                     'position while the rook remains active.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kd8',
                                      'purpose': 'Black approaches the rook and tries to reduce its '
                                                 'influence.',
                                      'explanation': 'Black’s king moves from e8 to d8 and approaches the '
                                                     'seventh rank.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kg3',
                                      'purpose': 'Bring the king closer to the action.',
                                      'explanation': 'White centralizes the king on g3, supporting the rook.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kc8',
                                      'purpose': 'Black continues to approach.',
                                      'explanation': 'Black moves to c8 and continues to challenge the '
                                                     'rook’s activity.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Rh7',
                                      'purpose': 'Shift the rook to attack the h-pawn.',
                                      'explanation': 'The rook moves from b7 to h7, attacking the remaining '
                                                     'h-pawn and staying on the seventh rank.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kd8',
                                      'purpose': 'Black keeps the king active.',
                                      'explanation': 'Black returns to d8; White keeps the rook active and '
                                                     'the king improving.',
                                      'highlights': {},
                                      'arrows': []}]},
                          {'id': 'defence',
                           'label': 'Defensive variation',
                           'intro': 'Alternative: White improves the king first, then captures b7 with check '
                                    'and shifts the rook across the seventh.',
                           'steps': [{'san': 'Kg2',
                                      'purpose': 'Improve the king before taking the pawn.',
                                      'explanation': 'White moves the king from g1 to g2, preparing to '
                                                     'support the rook.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kd7',
                                      'purpose': 'Black centralizes.',
                                      'explanation': 'Black moves to d7 and keeps the king active.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Rxb7+',
                                      'purpose': 'Capture b7 with check and keep the rook active.',
                                      'explanation': 'The rook captures b7 with check along the seventh '
                                                     'rank. The rook remains active and restricts Black.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kc6',
                                      'purpose': 'Black steps away from check.',
                                      'explanation': 'Black moves the king from d7 to c6 to escape check.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Rg7',
                                      'purpose': 'Move the rook across the seventh rank.',
                                      'explanation': 'The rook shifts to g7, remaining on the seventh rank '
                                                     'and keeping pressure on the kingside.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kd5',
                                      'purpose': 'Black approaches the rook.',
                                      'explanation': 'Black centralizes to d5 and tries to approach the '
                                                     'rook.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kf2',
                                      'purpose': 'Bring the king toward the centre.',
                                      'explanation': 'White brings the king toward the centre.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Ke4',
                                      'purpose': 'Black centralizes and challenges the rook.',
                                      'explanation': 'Black centralizes to e4; White still has the active '
                                                     'rook and a favourable rook ending.',
                                      'highlights': {},
                                      'arrows': []}]}],
  'prompt_x_standard': 'Complete main line and defensive variation with a move-by-move explanation for every '
                       'move.'},
 {'id': 13,
  'module': 'Queen and Minor-Piece Endgames',
  'title': 'Wrong-Coloured Bishop',
  'level': 'Advanced',
  'player': 'w',
  'fen': '5k2/8/4K2P/5B2/8/8/8/8 w - - 0 1',
  'objective': 'Understand when a wrong-coloured bishop and rook pawn can still win: keep the defending king '
               'out of the promotion corner until your king can control the queening square.',
  'lesson': 'White has king e6, bishop f5 and an h-pawn on h6 against the black king on f8. The h-pawn '
            'promotes on h8, a dark square, while the bishop on f5 is light-squared and can never control '
            'h8. That does not mean the position is automatically drawn: Black is not yet in the corner. '
            'White can win by preserving the h6-pawn as a barrier against g7, placing the bishop on h7 to '
            'control g8, and bringing the king to g7. Only after the king controls h8 may the bishop leave '
            'h7 and the pawn advance. The defensive variation shows why 1.h7? is too early: it releases g7, '
            'allowing ...Kg7 and ...Kxh8 after promotion.',
  'task': 'Find the move that seals g8 while keeping g7 covered. Do not push the h-pawn yet. Follow the king '
          'route to g7, then decide when it is safe to move the bishop and advance the pawn. In the '
          'defensive variation, identify how ...Kg7 exploits the premature pawn push.',
  'strategic_idea': 'A wrong-coloured bishop cannot control the rook pawn’s queening square. The attacker '
                    'must therefore keep the defending king out of the corner with a bishop-and-pawn barrier '
                    'until the attacking king can take over control of h8.',
  'best_move_summary': '1.Bh7! — the bishop controls g8 while the h6-pawn controls g7. Keep the barrier '
                       'intact and bring the king to g7 before advancing the pawn.',
  'opponent_responses_and_alternatives': 'After 1.Bh7, the model defence is 1...Ke8. White improves the king '
                                         'with 2.Kf6 while maintaining the barrier; Black tests it with '
                                         '...Kf8. White continues 3.Kg6 and then 4.Kg7, taking control of '
                                         'h8. Only then does White move the bishop and advance the pawn. '
                                         'Black’s drawing resource is against the premature 1.h7?: 1...Kg7! '
                                         'enters the square that the pawn has stopped controlling, and after '
                                         '2.h8=Q+ Kxh8 the ending is king and bishop versus king.',
  'conclusion': 'The bishop’s colour tells you that it cannot control h8, but the kings’ positions decide '
                'the result. Keep the black king out of the corner with the bishop on h7 and the pawn on h6. '
                'Bring the white king to g7, then release the bishop and promote. If you push h7 before '
                'sealing g7, Black can reach the corner and draw.',
  'sample_answer': '1.Bh7! Ke8 2.Kf6 Kf8 3.Kg6 Ke8 4.Kg7 Kd8 5.Bg6 Ke7 6.h7 Kd6 7.h8=Q. The bishop controls '
                   'g8 and the h6-pawn controls g7, preventing Black from reaching h8. Once the white king '
                   'reaches g7 and controls h8, the bishop can move and the pawn can promote safely. If '
                   'White instead plays 1.h7? Kg7! 2.h8=Q+ Kxh8, Black captures the unprotected queen and '
                   'draws with king and bishop against king.',
  'sample_explanation': 'Do not judge the position from the bishop’s colour alone. The bishop cannot attack '
                        'the dark h8-square, but it can still help win by controlling g8 while the h6-pawn '
                        'controls g7. White must keep both squares closed until the king reaches g7 and '
                        'takes control of h8. The order is essential: 1.Bh7! first, king improvement second, '
                        'bishop release third, pawn promotion last.',
  'board_cues': {'highlights': {'e6': 'cue-king',
                                'f5': 'cue-key',
                                'h6': 'cue-target',
                                'f8': 'cue-enemy',
                                'g7': 'cue-zone',
                                'g8': 'cue-zone',
                                'h8': 'cue-warn'},
                 'arrows': [{'from': 'f5', 'to': 'h7', 'color': '#16834a'},
                            {'from': 'h6', 'to': 'g7', 'color': '#c2410c'}]},
  'solution_steps': [{'san': 'Bh7',
                      'purpose': 'Seal g8 with the bishop while the h6-pawn controls g7.',
                      'explanation': 'The bishop moves from f5 to h7. It controls g8, while the pawn on h6 '
                                     'controls g7. Together they close the two routes Black needs to reach '
                                     'the h8 promotion corner. Do not push the pawn yet: keeping it on h6 is '
                                     'essential because it guards g7.',
                      'highlights': {'f5': 'cue-key',
                                     'h7': 'cue-key',
                                     'g8': 'cue-zone',
                                     'g7': 'cue-zone',
                                     'h6': 'cue-target',
                                     'f8': 'cue-enemy'},
                      'arrows': [{'from': 'f5', 'to': 'h7', 'color': '#16834a'}]},
                     {'san': 'Ke8',
                      'purpose': 'Black’s king takes the only available route away from the barrier.',
                      'explanation': 'The black king moves from f8 to e8. The bishop controls g8 and the '
                                     'pawn controls g7, so Black cannot enter the corner. This is the key '
                                     'defensive idea: the attacker must keep the king outside the corner '
                                     'before the pawn advances.',
                      'highlights': {'e8': 'cue-enemy', 'g8': 'cue-zone', 'g7': 'cue-zone'},
                      'arrows': [{'from': 'f8', 'to': 'e8', 'color': '#c2410c'}]},
                     {'san': 'Kf6',
                      'purpose': 'Bring the white king closer without breaking the bishop-and-pawn barrier.',
                      'explanation': 'The white king steps from e6 to f6. The bishop stays on h7 and the '
                                     'pawn stays on h6, so g8 and g7 remain controlled. White improves the '
                                     'king while preserving the barrier; moving the bishop now would reopen '
                                     'the route to the corner.',
                      'highlights': {'f6': 'cue-key', 'h7': 'cue-key', 'h6': 'cue-target'},
                      'arrows': [{'from': 'e6', 'to': 'f6', 'color': '#16834a'}]},
                     {'san': 'Kf8',
                      'purpose': 'Black tests the barrier and tries to approach the pawn side.',
                      'explanation': 'Black returns to f8. The king still cannot pass through g8 or g7 '
                                     'because those squares remain controlled. White must continue to '
                                     'improve the king without releasing either square.',
                      'highlights': {'f8': 'cue-enemy', 'g8': 'cue-zone', 'g7': 'cue-zone'},
                      'arrows': [{'from': 'e8', 'to': 'f8', 'color': '#c2410c'}]},
                     {'san': 'Kg6',
                      'purpose': 'Advance the king while keeping both entry squares sealed.',
                      'explanation': 'The white king moves from f6 to g6. The pawn on h6 still controls g7, '
                                     'and the bishop on h7 still controls g8. Black cannot slip into the '
                                     'promotion corner. White is now close enough to take control of h8 with '
                                     'the king.',
                      'highlights': {'g6': 'cue-key', 'g7': 'cue-zone', 'g8': 'cue-zone', 'h8': 'cue-target'},
                      'arrows': [{'from': 'f6', 'to': 'g6', 'color': '#16834a'}]},
                     {'san': 'Ke8',
                      'purpose': 'Black retreats but remains unable to reach the corner.',
                      'explanation': 'Black returns to e8. The barrier remains intact: g7 is controlled by '
                                     'the h6-pawn and g8 by the bishop. The black king is still cut off from '
                                     'h8.',
                      'highlights': {'e8': 'cue-enemy', 'g7': 'cue-zone', 'g8': 'cue-zone'},
                      'arrows': [{'from': 'f8', 'to': 'e8', 'color': '#c2410c'}]},
                     {'san': 'Kg7',
                      'purpose': 'Take control of h8 with the king before moving the bishop.',
                      'explanation': 'The white king advances from g6 to g7. It now controls h8 directly. '
                                     'This is the critical moment: the king has taken over the job of '
                                     'guarding the promotion corner, so the bishop can finally leave h7 '
                                     'without allowing Black to enter.',
                      'highlights': {'g7': 'cue-key', 'h8': 'cue-zone', 'h7': 'cue-target'},
                      'arrows': [{'from': 'g6', 'to': 'g7', 'color': '#16834a'}]},
                     {'san': 'Kd8',
                      'purpose': 'Black’s king is too far away to stop the pawn once the corner is '
                                 'controlled.',
                      'explanation': 'Black retreats to d8. It cannot approach the h-pawn in time, and the '
                                     'white king controls the promotion square h8. White can now release the '
                                     'bishop barrier safely.',
                      'highlights': {'d8': 'cue-enemy', 'g7': 'cue-key', 'h8': 'cue-zone'},
                      'arrows': [{'from': 'e8', 'to': 'd8', 'color': '#c2410c'}]},
                     {'san': 'Bg6',
                      'purpose': 'Move the bishop away only after the king has secured h8.',
                      'explanation': 'The bishop moves from h7 to g6. This would have been premature earlier '
                                     'because it would have reopened g8. Now the white king on g7 controls '
                                     'h8 and the pawn still controls g7, so Black cannot use the corner. The '
                                     'bishop has completed its barrier task.',
                      'highlights': {'g6': 'cue-key', 'g7': 'cue-king', 'h8': 'cue-zone'},
                      'arrows': [{'from': 'h7', 'to': 'g6', 'color': '#16834a'}]},
                     {'san': 'Ke7',
                      'purpose': 'Black tries to return, but the king is too distant.',
                      'explanation': 'The black king moves from d8 to e7. It is still several moves away '
                                     'from the h-file, while White’s king protects the pawn’s queening '
                                     'square. The wrong-coloured bishop is no longer a problem because the '
                                     'king itself controls h8.',
                      'highlights': {'e7': 'cue-enemy', 'g7': 'cue-king', 'h8': 'cue-zone'},
                      'arrows': [{'from': 'd8', 'to': 'e7', 'color': '#c2410c'}]},
                     {'san': 'h7',
                      'purpose': 'Advance the pawn under the protection of the king.',
                      'explanation': 'The pawn advances from h6 to h7. The white king on g7 protects it and '
                                     'controls h8. The move is now safe: unlike the premature push, Black '
                                     'cannot enter g7 or capture the pawn.',
                      'highlights': {'h7': 'cue-key', 'g7': 'cue-king', 'h8': 'cue-zone'},
                      'arrows': [{'from': 'h6', 'to': 'h7', 'color': '#16834a'}]},
                     {'san': 'Kd6',
                      'purpose': 'Black makes a final attempt to approach the promotion square.',
                      'explanation': 'Black moves from e7 to d6, but the king is too far away to stop the '
                                     'pawn. The white king supports the promotion square and prevents the '
                                     'black king from capturing the new queen.',
                      'highlights': {'d6': 'cue-enemy', 'h7': 'cue-key', 'h8': 'cue-zone'},
                      'arrows': [{'from': 'e7', 'to': 'd6', 'color': '#c2410c'}]},
                     {'san': 'h8=Q',
                      'purpose': 'Promote with the king protecting the new queen.',
                      'explanation': 'The h-pawn promotes on h8. The white king on g7 protects the queen, so '
                                     'the black king cannot capture it. White wins because the defending '
                                     'king was kept out of the corner until the white king could take '
                                     'control of h8.',
                      'highlights': {'h8': 'cue-key', 'g7': 'cue-king', 'd6': 'cue-enemy'},
                      'arrows': [{'from': 'h7', 'to': 'h8', 'color': '#16834a'}]}],
  'solution_intro': 'Winning plan: seal g8 with the bishop and g7 with the pawn, bring the king to g7, then '
                    'promote.',
  'solution_variations': [{'id': 'main',
                           'label': 'Main line — keep the king out',
                           'intro': 'White wins by maintaining the barrier until the king reaches g7 and '
                                    'controls h8. The h-pawn advances only after the bishop can safely leave '
                                    'h7.',
                           'expected_terminal': 'promotion',
                           'steps': [{'san': 'Bh7',
                                      'purpose': 'Seal g8 with the bishop while the h6-pawn controls g7.',
                                      'explanation': 'The bishop moves from f5 to h7. It controls g8, while '
                                                     'the pawn on h6 controls g7. Together they close the '
                                                     'two routes Black needs to reach the h8 promotion '
                                                     'corner. Do not push the pawn yet: keeping it on h6 is '
                                                     'essential because it guards g7.',
                                      'highlights': {'f5': 'cue-key',
                                                     'h7': 'cue-key',
                                                     'g8': 'cue-zone',
                                                     'g7': 'cue-zone',
                                                     'h6': 'cue-target',
                                                     'f8': 'cue-enemy'},
                                      'arrows': [{'from': 'f5', 'to': 'h7', 'color': '#16834a'}]},
                                     {'san': 'Ke8',
                                      'purpose': 'Black’s king takes the only available route away from the '
                                                 'barrier.',
                                      'explanation': 'The black king moves from f8 to e8. The bishop '
                                                     'controls g8 and the pawn controls g7, so Black cannot '
                                                     'enter the corner. This is the key defensive idea: the '
                                                     'attacker must keep the king outside the corner before '
                                                     'the pawn advances.',
                                      'highlights': {'e8': 'cue-enemy', 'g8': 'cue-zone', 'g7': 'cue-zone'},
                                      'arrows': [{'from': 'f8', 'to': 'e8', 'color': '#c2410c'}]},
                                     {'san': 'Kf6',
                                      'purpose': 'Bring the white king closer without breaking the '
                                                 'bishop-and-pawn barrier.',
                                      'explanation': 'The white king steps from e6 to f6. The bishop stays '
                                                     'on h7 and the pawn stays on h6, so g8 and g7 remain '
                                                     'controlled. White improves the king while preserving '
                                                     'the barrier; moving the bishop now would reopen the '
                                                     'route to the corner.',
                                      'highlights': {'f6': 'cue-key', 'h7': 'cue-key', 'h6': 'cue-target'},
                                      'arrows': [{'from': 'e6', 'to': 'f6', 'color': '#16834a'}]},
                                     {'san': 'Kf8',
                                      'purpose': 'Black tests the barrier and tries to approach the pawn '
                                                 'side.',
                                      'explanation': 'Black returns to f8. The king still cannot pass '
                                                     'through g8 or g7 because those squares remain '
                                                     'controlled. White must continue to improve the king '
                                                     'without releasing either square.',
                                      'highlights': {'f8': 'cue-enemy', 'g8': 'cue-zone', 'g7': 'cue-zone'},
                                      'arrows': [{'from': 'e8', 'to': 'f8', 'color': '#c2410c'}]},
                                     {'san': 'Kg6',
                                      'purpose': 'Advance the king while keeping both entry squares sealed.',
                                      'explanation': 'The white king moves from f6 to g6. The pawn on h6 '
                                                     'still controls g7, and the bishop on h7 still controls '
                                                     'g8. Black cannot slip into the promotion corner. White '
                                                     'is now close enough to take control of h8 with the '
                                                     'king.',
                                      'highlights': {'g6': 'cue-key',
                                                     'g7': 'cue-zone',
                                                     'g8': 'cue-zone',
                                                     'h8': 'cue-target'},
                                      'arrows': [{'from': 'f6', 'to': 'g6', 'color': '#16834a'}]},
                                     {'san': 'Ke8',
                                      'purpose': 'Black retreats but remains unable to reach the corner.',
                                      'explanation': 'Black returns to e8. The barrier remains intact: g7 is '
                                                     'controlled by the h6-pawn and g8 by the bishop. The '
                                                     'black king is still cut off from h8.',
                                      'highlights': {'e8': 'cue-enemy', 'g7': 'cue-zone', 'g8': 'cue-zone'},
                                      'arrows': [{'from': 'f8', 'to': 'e8', 'color': '#c2410c'}]},
                                     {'san': 'Kg7',
                                      'purpose': 'Take control of h8 with the king before moving the bishop.',
                                      'explanation': 'The white king advances from g6 to g7. It now controls '
                                                     'h8 directly. This is the critical moment: the king has '
                                                     'taken over the job of guarding the promotion corner, '
                                                     'so the bishop can finally leave h7 without allowing '
                                                     'Black to enter.',
                                      'highlights': {'g7': 'cue-key', 'h8': 'cue-zone', 'h7': 'cue-target'},
                                      'arrows': [{'from': 'g6', 'to': 'g7', 'color': '#16834a'}]},
                                     {'san': 'Kd8',
                                      'purpose': 'Black’s king is too far away to stop the pawn once the '
                                                 'corner is controlled.',
                                      'explanation': 'Black retreats to d8. It cannot approach the h-pawn in '
                                                     'time, and the white king controls the promotion square '
                                                     'h8. White can now release the bishop barrier safely.',
                                      'highlights': {'d8': 'cue-enemy', 'g7': 'cue-key', 'h8': 'cue-zone'},
                                      'arrows': [{'from': 'e8', 'to': 'd8', 'color': '#c2410c'}]},
                                     {'san': 'Bg6',
                                      'purpose': 'Move the bishop away only after the king has secured h8.',
                                      'explanation': 'The bishop moves from h7 to g6. This would have been '
                                                     'premature earlier because it would have reopened g8. '
                                                     'Now the white king on g7 controls h8 and the pawn '
                                                     'still controls g7, so Black cannot use the corner. The '
                                                     'bishop has completed its barrier task.',
                                      'highlights': {'g6': 'cue-key', 'g7': 'cue-king', 'h8': 'cue-zone'},
                                      'arrows': [{'from': 'h7', 'to': 'g6', 'color': '#16834a'}]},
                                     {'san': 'Ke7',
                                      'purpose': 'Black tries to return, but the king is too distant.',
                                      'explanation': 'The black king moves from d8 to e7. It is still '
                                                     'several moves away from the h-file, while White’s king '
                                                     'protects the pawn’s queening square. The '
                                                     'wrong-coloured bishop is no longer a problem because '
                                                     'the king itself controls h8.',
                                      'highlights': {'e7': 'cue-enemy', 'g7': 'cue-king', 'h8': 'cue-zone'},
                                      'arrows': [{'from': 'd8', 'to': 'e7', 'color': '#c2410c'}]},
                                     {'san': 'h7',
                                      'purpose': 'Advance the pawn under the protection of the king.',
                                      'explanation': 'The pawn advances from h6 to h7. The white king on g7 '
                                                     'protects it and controls h8. The move is now safe: '
                                                     'unlike the premature push, Black cannot enter g7 or '
                                                     'capture the pawn.',
                                      'highlights': {'h7': 'cue-key', 'g7': 'cue-king', 'h8': 'cue-zone'},
                                      'arrows': [{'from': 'h6', 'to': 'h7', 'color': '#16834a'}]},
                                     {'san': 'Kd6',
                                      'purpose': 'Black makes a final attempt to approach the promotion '
                                                 'square.',
                                      'explanation': 'Black moves from e7 to d6, but the king is too far '
                                                     'away to stop the pawn. The white king supports the '
                                                     'promotion square and prevents the black king from '
                                                     'capturing the new queen.',
                                      'highlights': {'d6': 'cue-enemy', 'h7': 'cue-key', 'h8': 'cue-zone'},
                                      'arrows': [{'from': 'e7', 'to': 'd6', 'color': '#c2410c'}]},
                                     {'san': 'h8=Q',
                                      'purpose': 'Promote with the king protecting the new queen.',
                                      'explanation': 'The h-pawn promotes on h8. The white king on g7 '
                                                     'protects the queen, so the black king cannot capture '
                                                     'it. White wins because the defending king was kept out '
                                                     'of the corner until the white king could take control '
                                                     'of h8.',
                                      'highlights': {'h8': 'cue-key', 'g7': 'cue-king', 'd6': 'cue-enemy'},
                                      'arrows': [{'from': 'h7', 'to': 'h8', 'color': '#16834a'}]}]},
                          {'id': 'defence',
                           'label': 'Defensive variation — premature pawn push',
                           'intro': 'White tries 1.h7? too early. Black uses the newly opened g7-square, '
                                    'reaches the corner and captures the unprotected promoted queen. The '
                                    'resulting king-and-bishop versus king ending is drawn.',
                           'expected_terminal': 'insufficient_material',
                           'steps': [{'san': 'h7',
                                      'purpose': 'This is the tempting but premature pawn push.',
                                      'explanation': 'White advances h6-h7 before sealing g7. The pawn no '
                                                     'longer controls g7, creating an entry square for '
                                                     'Black’s king. This is the mistake the lesson is '
                                                     'designed to prevent.',
                                      'highlights': {'h7': 'cue-warn',
                                                     'g7': 'cue-zone',
                                                     'f5': 'cue-key',
                                                     'f8': 'cue-enemy'},
                                      'arrows': [{'from': 'h6', 'to': 'h7', 'color': '#c2410c'}]},
                                     {'san': 'Kg7',
                                      'purpose': 'Black uses the newly opened g7-square to reach the '
                                                 'promotion corner.',
                                      'explanation': 'The black king moves from f8 to g7. Because White '
                                                     'pushed the pawn too early, g7 is no longer controlled '
                                                     'by the h-pawn. The black king now attacks the h8 '
                                                     'promotion square and can capture a queen promoted '
                                                     'there.',
                                      'highlights': {'g7': 'cue-enemy', 'h8': 'cue-warn'},
                                      'arrows': [{'from': 'f8', 'to': 'g7', 'color': '#c2410c'}]},
                                     {'san': 'h8=Q+',
                                      'purpose': 'White promotes, but the new queen is not protected.',
                                      'explanation': 'White promotes on h8 with check against the king on '
                                                     'g7. However, the white king on e6 is too far away and '
                                                     'the light-squared bishop on f5 cannot protect h8. The '
                                                     'queen is therefore vulnerable to capture.',
                                      'highlights': {'h8': 'cue-warn',
                                                     'g7': 'cue-enemy',
                                                     'e6': 'cue-king',
                                                     'f5': 'cue-key'},
                                      'arrows': [{'from': 'h7', 'to': 'h8', 'color': '#16834a'}]},
                                     {'san': 'Kxh8',
                                      'purpose': 'Black captures the undefended queen and reaches a drawn '
                                                 'king-and-bishop ending.',
                                      'explanation': 'The black king captures the queen on h8. The bishop is '
                                                     'the wrong colour for this rook pawn: it cannot control '
                                                     'h8. White is left with king and bishop against a bare '
                                                     'king, which is a theoretical draw.',
                                      'highlights': {'h8': 'cue-enemy', 'f5': 'cue-key'},
                                      'arrows': [{'from': 'g7', 'to': 'h8', 'color': '#c2410c'}]}]}],
  'required_first_move': 'Bh7',
  'prompt_x_standard': 'Complete main line and defensive variation with a move-by-move explanation for every '
                       'move.'},
 {'id': 14,
  'module': 'Queen and Minor-Piece Endgames',
  'title': 'Bishop vs Knight: Activity and Outposts',
  'level': 'Intermediate',
  'player': 'w',
  'fen': '8/8/2n1k3/4p3/P3K3/8/8/2B5 w - - 0 1',
  'objective': 'Compare a bishop’s long-range diagonal pressure with a knight’s ability to occupy central '
               'outposts and create tactical checks.',
  'lesson': 'This is a balanced minor-piece ending, not a forced win for either side. White has a bishop, '
            'king and a passed a-pawn; Black has a knight, king and e-pawn. The position is deliberately '
            'useful for comparing piece activity rather than proving that one minor piece is always '
            'superior. In the main line, White develops with Bb2 and Bc3, placing the bishop on a diagonal '
            'that pressures e5. Black answers with active king moves and finally ...e4, moving the pawn away '
            'from the white king’s attack. In the alternative line, Black uses ...Na5 and ...Nb3 to seek '
            'advanced knight squares. White challenges the route with Bb4, but the knight can later jump to '
            'c1 with check. The key lesson is to evaluate the actual pawn structure, open diagonals, '
            'outposts, king activity and tactical routes. A bishop is not automatically better in an open '
            'position, and a knight is not automatically better in a closed one.',
  'task': 'Study both lines. In the main line, identify the bishop’s diagonal pressure on e5 and the king’s '
          'attack on that pawn. In the alternative, identify the knight’s route from c6 to a5 to b3 and its '
          'checking jump to c1. Decide which piece is more effective from the actual squares available.',
  'strategic_idea': 'The bishop influences long diagonals and distant targets; the knight controls nearby '
                    'squares by jumping and can use protected outposts. Compare the pieces through concrete '
                    'targets, pawn structure, king activity and tactical possibilities—not slogans.',
  'best_move_summary': '1.Bb2 is a sound developing move. It prepares Bc3 and places pressure on e5, while '
                       'keeping the position balanced. The lesson is a positional comparison, not a forced '
                       'advantage.',
  'opponent_responses_and_alternatives': 'Black can meet White’s development with ...Kd6 and ...Kc5, then '
                                         'use ...e4 to remove the e5-pawn from the white king’s attack. '
                                         'Alternatively, ...Na5 and ...Nb3 demonstrate the knight’s ability '
                                         'to seek advanced squares and create a check from c1. These are '
                                         'illustrative plans rather than forced lines; judge them by the '
                                         'activity and targets each plan creates.',
  'conclusion': 'Judge bishop versus knight by the position in front of you. Ask whether the bishop has open '
                'diagonals and targets, whether the knight has stable outposts, which king is more active, '
                'and whether either side has a pawn break or tactical check. In this position both pieces '
                'have useful resources, so neither wins by reputation alone.',
  'sample_answer': 'White’s bishop is useful because it can pressure e5 from c3 and influence distant '
                   'squares. Black’s knight is useful because it controls central squares and can use '
                   'a5-b3-c1 as an active route. The kings also matter: White attacks e5 with Kf6, while '
                   'Black can answer ...e4. The position remains balanced and must be judged by concrete '
                   'activity.',
  'sample_explanation': 'The bishop’s long-range influence is visible on the c3-d4-e5 diagonal, but Black '
                        'can defend and then advance the e-pawn. The knight’s strength is different: it '
                        'controls central squares and can give a check from c1. The stronger piece depends '
                        'on whether diagonals or outposts matter more in the resulting pawn structure.',
  'board_cues': {'highlights': {'c1': 'cue-key', 'c6': 'cue-enemy', 'e5': 'cue-target', 'e4': 'cue-king'},
                 'arrows': [{'from': 'c1', 'to': 'b2', 'color': '#16834a'},
                            {'from': 'c3', 'to': 'e5', 'color': '#16834a'},
                            {'from': 'c6', 'to': 'a5', 'color': '#c2410c'}]},
  'solution_steps': [{'san': 'Bb2',
                      'purpose': 'Develop the bishop and put pressure on the central pawn.',
                      'explanation': 'The bishop leaves c1 for b2 and joins the long diagonal. It eyes the '
                                     'central e5-pawn along c3 and d4, although Black can still defend that '
                                     'pawn.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'Kd6',
                      'purpose': 'Centralize the king and support the central structure.',
                      'explanation': 'Black brings the king from e6 to d6. The king becomes more active and '
                                     'helps control central entry squares instead of leaving the knight to '
                                     'work alone.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'Bc3',
                      'purpose': 'Place the bishop on a more direct diagonal toward e5.',
                      'explanation': 'From c3 the bishop looks through d4 toward e5. This is a useful '
                                     'long-range pressure point, but the knight on c6 also helps defend e5.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'Kc5',
                      'purpose': 'Black improves the king while keeping the knight active.',
                      'explanation': 'The black king steps toward c5. Black keeps the position compact and '
                                     'contests central squares; the knight remains the key piece for '
                                     'controlling d4 and e5.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'Kf5',
                      'purpose': 'Activate the white king without abandoning the bishop.',
                      'explanation': 'White centralizes from e4 to f5. The king becomes more active on the '
                                     'kingside, showing that minor-piece endings are decided by king '
                                     'activity as well as piece type.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'Kd5',
                      'purpose': 'Black meets the king in the centre.',
                      'explanation': 'The black king moves to d5 and contests central territory. Black '
                                     'avoids passivity and keeps the white king from advancing freely.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'Kf6',
                      'purpose': 'Improve the king and increase pressure on e5.',
                      'explanation': 'White steps to f6. The king attacks e5, so Black must decide how to '
                                     'handle the central pawn. The bishop still supports the central squares '
                                     'from a distance.',
                      'highlights': {},
                      'arrows': []},
                     {'san': 'e4',
                      'purpose': 'Black advances the pawn to escape the king’s direct attack.',
                      'explanation': 'Black pushes e5-e4. This removes the pawn from the king’s attack on e5 '
                                     'and gains space. It is a practical counterplay idea: the knight '
                                     'controls central squares while the pawn restricts White’s king.',
                      'highlights': {},
                      'arrows': []}],
  'solution_intro': 'Main line: White develops the bishop and pressures e5; Black uses active king play and '
                    'a central pawn advance to maintain balance.',
  'solution_variations': [{'id': 'main',
                           'label': 'Main line — Bishop pressure',
                           'intro': 'Follow the bishop’s diagonal pressure on e5 and Black’s ...e4 '
                                    'counterplay. Neither side is forced to win.',
                           'steps': [{'san': 'Bb2',
                                      'purpose': 'Develop the bishop and put pressure on the central pawn.',
                                      'explanation': 'The bishop leaves c1 for b2 and joins the long '
                                                     'diagonal. It eyes the central e5-pawn along c3 and d4, '
                                                     'although Black can still defend that pawn.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kd6',
                                      'purpose': 'Centralize the king and support the central structure.',
                                      'explanation': 'Black brings the king from e6 to d6. The king becomes '
                                                     'more active and helps control central entry squares '
                                                     'instead of leaving the knight to work alone.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Bc3',
                                      'purpose': 'Place the bishop on a more direct diagonal toward e5.',
                                      'explanation': 'From c3 the bishop looks through d4 toward e5. This is '
                                                     'a useful long-range pressure point, but the knight on '
                                                     'c6 also helps defend e5.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kc5',
                                      'purpose': 'Black improves the king while keeping the knight active.',
                                      'explanation': 'The black king steps toward c5. Black keeps the '
                                                     'position compact and contests central squares; the '
                                                     'knight remains the key piece for controlling d4 and '
                                                     'e5.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kf5',
                                      'purpose': 'Activate the white king without abandoning the bishop.',
                                      'explanation': 'White centralizes from e4 to f5. The king becomes more '
                                                     'active on the kingside, showing that minor-piece '
                                                     'endings are decided by king activity as well as piece '
                                                     'type.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kd5',
                                      'purpose': 'Black meets the king in the centre.',
                                      'explanation': 'The black king moves to d5 and contests central '
                                                     'territory. Black avoids passivity and keeps the white '
                                                     'king from advancing freely.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kf6',
                                      'purpose': 'Improve the king and increase pressure on e5.',
                                      'explanation': 'White steps to f6. The king attacks e5, so Black must '
                                                     'decide how to handle the central pawn. The bishop '
                                                     'still supports the central squares from a distance.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'e4',
                                      'purpose': 'Black advances the pawn to escape the king’s direct '
                                                 'attack.',
                                      'explanation': 'Black pushes e5-e4. This removes the pawn from the '
                                                     'king’s attack on e5 and gains space. It is a practical '
                                                     'counterplay idea: the knight controls central squares '
                                                     'while the pawn restricts White’s king.',
                                      'highlights': {},
                                      'arrows': []}]},
                          {'id': 'defence',
                           'label': 'Defensive variation — Knight outpost',
                           'intro': 'Follow the knight’s route to b3 and its checking jump to c1. Compare '
                                    'its short-range control with the bishop’s diagonals.',
                           'steps': [{'san': 'Ba3',
                                      'purpose': 'Develop the bishop along the a3-f8 diagonal.',
                                      'explanation': 'White places the bishop on a3, where it controls b4, '
                                                     'c5 and d6. This is a different diagonal from the main '
                                                     'line and gives White a way to challenge Black’s '
                                                     'central setup.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Na5',
                                      'purpose': 'Black seeks an advanced knight route.',
                                      'explanation': 'The knight jumps from c6 to a5. It eyes b3 and c4 and '
                                                     'looks for a stable advanced square, but it must remain '
                                                     'alert to the bishop’s diagonal.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Bb4',
                                      'purpose': 'Challenge the knight before it settles.',
                                      'explanation': 'The bishop moves to b4 and attacks the knight on a5 '
                                                     'along the diagonal. This illustrates a bishop’s '
                                                     'ability to challenge a distant piece without '
                                                     'approaching it with the king.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Nb3',
                                      'purpose': 'Retreat to an advanced square and retain checking chances.',
                                      'explanation': 'The knight moves to b3, avoiding the bishop’s attack. '
                                                     'From b3 it controls d2, d4 and c5, and it may later '
                                                     'use c1 to give check.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kd3',
                                      'purpose': 'Bring the king toward the centre.',
                                      'explanation': 'White centralizes the king from e4 to d3. The king '
                                                     'supports central squares, but the knight’s unusual '
                                                     'route means White must watch for checks as well as '
                                                     'outposts.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Kd5',
                                      'purpose': 'Black contests the central squares with the king.',
                                      'explanation': 'Black moves the king to d5. The kings face one another '
                                                     'with d4 between them, and Black combines king activity '
                                                     'with the knight’s control of nearby squares.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Ke2',
                                      'purpose': 'Step away from the knight’s central influence.',
                                      'explanation': 'White moves the king to e2. This avoids stepping onto '
                                                     'squares controlled by the knight, but it also allows '
                                                     'Black to demonstrate the knight’s checking geometry.',
                                      'highlights': {},
                                      'arrows': []},
                                     {'san': 'Nc1+',
                                      'purpose': 'Use the knight’s jump to gain tempo with check.',
                                      'explanation': 'The knight jumps from b3 to c1 with check against the '
                                                     'king on e2. Unlike a bishop’s long diagonal, a knight '
                                                     'can attack a square by jumping over intervening '
                                                     'pieces; this is one of its major strengths.',
                                      'highlights': {},
                                      'arrows': []}]}],
  'required_first_move': 'Bb2',
  'prompt_x_standard': 'Complete main line and defensive variation with a move-by-move explanation for every '
                       'move.'},
 {'id': 15,
  'module': 'Essential Checkmates',
  'title': 'Queen-and-King Checkmate',
  'level': 'Beginner',
  'player': 'w',
  'fen': '8/8/8/4k3/8/4K3/8/7Q w - - 0 1',
  'objective': 'Learn the method for mating with a queen and king: restrict the enemy king, bring your own '
               'king up, drive it to the edge, and keep it from being stalemated.',
  'lesson': 'White has a queen and king against a lone black king, which is placed in the centre on e5. A '
            'queen cannot mate a king in the open. The method has three stages. First, the queen restricts '
            'the king and cuts off the squares near the centre. Second, the white king walks up to support '
            'the queen. Third, checks drive the king to the edge, where a queen check supported by the king '
            'finishes the game. The only serious danger is stalemate: a king with no legal move that is not '
            'in check is a draw, so until the final check, Black must always keep at least one legal move.',
  'task': "Before each move, count Black's legal replies. Identify the move that leaves Black with one "
          'reply, and the move where the white king joins the attack.',
  'strategic_idea': 'A queen restricts from a distance; the king joins once it is safe; checks push the king '
                    'toward the edge; the king protects the queen for the mate.',
  'best_move_summary': '1.Qc6! The queen restricts the black king from a distance. Black has only one legal '
                       'reply, 1...Kf5.',
  'opponent_responses_and_alternatives': "After 1.Qc6, Black's only legal move is 1...Kf5. After 2.Qd6, "
                                         'Black chooses between 2...Kg5 (the main line) and 2...Kg4 (the '
                                         'defensive variation). Both routes end in the same mating pattern '
                                         'on the kingside. After 4.Qg6+ Black can also play 4...Kh3, which '
                                         'is mated in two more moves: 5.Kf3 Kh4 6.Qg4#.',
  'conclusion': 'Restrict, approach, drive, mate. Keep the queen out of reach, bring your king up, and check '
                'the enemy king toward the edge. Never let the enemy king run out of legal moves before the '
                'mate.',
  'sample_answer': '1.Qc6! Kf5 2.Qd6 Kg5 3.Ke4 Kg4 4.Qg6+ Kh4 5.Kf3 Kh3 6.Qg3#',
  'sample_explanation': 'The queen restricts the king first, then the white king joins the attack. The queen '
                        'check on g6 drives the king to the h-file, and the king on f3 protects the queen on '
                        'g3 for the final checkmate.',
  'board_cues': {'highlights': {'e3': 'cue-king', 'e5': 'cue-enemy', 'h1': 'cue-key'}, 'arrows': []},
  'solution_intro': 'Watch the net close: the queen restricts the king, the white king approaches, and the '
                    'final queen check ends the game.',
  'solution_steps': [{'san': 'Qc6',
                      'purpose': 'Restrict the king from a distance.',
                      'explanation': 'The queen travels along the h1–a8 diagonal to c6. From c6 it controls '
                                     "the whole sixth rank and the d5–e4 diagonal. White's king on e3 "
                                     "already covers d4, e4 and f4. Black's king on e5 is left with a single "
                                     'legal move, so the queen restricts the king without standing next to '
                                     'it. Principle: Restrict from a distance: keep the queen out of the '
                                     "king's reach while covering the squares around it.",
                      'highlights': {'e5': 'cue-enemy',
                                     'e3': 'cue-king',
                                     'd4': 'cue-zone',
                                     'e4': 'cue-zone',
                                     'f4': 'cue-zone',
                                     'd5': 'cue-zone',
                                     'd6': 'cue-zone',
                                     'e6': 'cue-zone',
                                     'f6': 'cue-zone',
                                     'c6': 'cue-key'},
                      'arrows': [{'from': 'h1', 'to': 'c6', 'color': '#16834a'}]},
                     {'san': 'Kf5',
                      'purpose': 'Black has no choice.',
                      'explanation': "Black's only legal reply is Kf5, moving toward the kingside. Every "
                                     'other king move would step onto a square covered by the queen or the '
                                     'white king.',
                      'highlights': {'e3': 'cue-enemy', 'f5': 'cue-key', 'e4': 'cue-zone', 'f4': 'cue-zone'},
                      'arrows': [{'from': 'e5', 'to': 'f5', 'color': '#c2410c'}]},
                     {'san': 'Qd6',
                      'purpose': 'Shrink the box.',
                      'explanation': 'The queen moves along the sixth rank to d6. It now covers e5, f4 and '
                                     'g3 as well as the rank, so the black king on f5 has only two legal '
                                     "moves: Kg5 and Kg4. Principle: Count the enemy king's legal moves "
                                     'after every move. Each good move should reduce that number.',
                      'highlights': {'f5': 'cue-enemy',
                                     'e3': 'cue-king',
                                     'e4': 'cue-zone',
                                     'f4': 'cue-zone',
                                     'e5': 'cue-zone',
                                     'e6': 'cue-zone',
                                     'f6': 'cue-zone',
                                     'g6': 'cue-zone',
                                     'd6': 'cue-key'},
                      'arrows': [{'from': 'c6', 'to': 'd6', 'color': '#16834a'}]},
                     {'san': 'Kg5',
                      'purpose': 'Black keeps the longest resistance.',
                      'explanation': 'Kg5 is the stronger of the two options: it prolongs the defence, so '
                                     'the mate takes four more moves. After Kg4 it takes three. The '
                                     'defensive variation follows Kg4.',
                      'highlights': {'e3': 'cue-enemy', 'g5': 'cue-key', 'f4': 'cue-zone'},
                      'arrows': [{'from': 'f5', 'to': 'g5', 'color': '#c2410c'}]},
                     {'san': 'Ke4',
                      'purpose': 'Bring the king up.',
                      'explanation': 'The white king steps to e4. Once the queen controls the squares around '
                                     'the enemy king, the attacking king can safely approach. Black now has '
                                     'three legal moves: Kh5, Kh4 and Kg4. Principle: The king joins the '
                                     'attack as soon as it is safe; it is the second attacking piece, not a '
                                     'spectator.',
                      'highlights': {'g5': 'cue-enemy',
                                     'e4': 'cue-key',
                                     'f4': 'cue-zone',
                                     'f5': 'cue-zone',
                                     'f6': 'cue-zone',
                                     'g6': 'cue-zone',
                                     'h6': 'cue-zone'},
                      'arrows': [{'from': 'e3', 'to': 'e4', 'color': '#16834a'}]},
                     {'san': 'Kg4',
                      'purpose': 'Black stays on the g-file.',
                      'explanation': 'Kg4 keeps the black king near the edge of the board, where the mating '
                                     'net is easiest to build.',
                      'highlights': {'e4': 'cue-enemy',
                                     'g4': 'cue-key',
                                     'f3': 'cue-zone',
                                     'f4': 'cue-zone',
                                     'f5': 'cue-zone'},
                      'arrows': [{'from': 'g5', 'to': 'g4', 'color': '#c2410c'}]},
                     {'san': 'Qg6+',
                      'purpose': 'Check to drive the king to the edge.',
                      'explanation': 'Qg6+ checks along the g-file. The check does not give Black any new '
                                     'square: the king must move toward the h-file, and it has only two '
                                     'replies, Kh4 and Kh3. Principle: A check is most useful when it pushes '
                                     'the king toward the edge without giving it new squares.',
                      'highlights': {'g4': 'cue-enemy',
                                     'e4': 'cue-king',
                                     'f3': 'cue-zone',
                                     'f4': 'cue-zone',
                                     'f5': 'cue-zone',
                                     'g5': 'cue-zone',
                                     'h5': 'cue-zone',
                                     'g6': 'cue-key'},
                      'arrows': [{'from': 'd6', 'to': 'g6', 'color': '#16834a'}]},
                     {'san': 'Kh4',
                      'purpose': 'The king reaches the edge.',
                      'explanation': 'Kh4 puts the black king on the h-file. The queen and the white king '
                                     'now cover the squares around it.',
                      'highlights': {'e4': 'cue-enemy', 'h4': 'cue-key'},
                      'arrows': [{'from': 'g4', 'to': 'h4', 'color': '#c2410c'}]},
                     {'san': 'Kf3',
                      'purpose': 'Approach with the king, and keep Black a legal move.',
                      'explanation': 'Kf3 covers g2, g3 and g4, so the king is ready to protect the queen on '
                                     'g3. Black now has exactly one legal move, Kh3. The position is not '
                                     'stalemate because Black is not left without a move. Principle: '
                                     'Stalemate is a draw: a king with no legal move and not in check. '
                                     'Before the last check, make sure the enemy king still has a legal '
                                     'reply.',
                      'highlights': {'h4': 'cue-enemy',
                                     'f3': 'cue-key',
                                     'g3': 'cue-zone',
                                     'g4': 'cue-zone',
                                     'g5': 'cue-zone',
                                     'h5': 'cue-zone'},
                      'arrows': [{'from': 'e4', 'to': 'f3', 'color': '#16834a'}]},
                     {'san': 'Kh3',
                      'purpose': 'The only legal move.',
                      'explanation': 'Black must play Kh3. Every other square is covered by the queen or the '
                                     'white king.',
                      'highlights': {'f3': 'cue-enemy',
                                     'h3': 'cue-key',
                                     'g2': 'cue-zone',
                                     'g3': 'cue-zone',
                                     'g4': 'cue-zone'},
                      'arrows': [{'from': 'h4', 'to': 'h3', 'color': '#c2410c'}]},
                     {'san': 'Qg3#',
                      'purpose': 'Checkmate.',
                      'explanation': 'Qg3 checks the king on h3. It cannot escape: g2 and h2 are covered by '
                                     'the king on f3 and the queen, h4 and g4 are covered by the queen, and '
                                     'Black cannot capture on g3 because the white king protects it. '
                                     'Principle: Queen and king mate: the queen gives check on the square '
                                     'next to the enemy king, and the king protects the queen so it cannot '
                                     'be captured.',
                      'highlights': {'h3': 'cue-enemy',
                                     'f3': 'cue-king',
                                     'g2': 'cue-zone',
                                     'h2': 'cue-zone',
                                     'g4': 'cue-zone',
                                     'h4': 'cue-zone',
                                     'g3': 'cue-key'},
                      'arrows': [{'from': 'g6', 'to': 'g3', 'color': '#16834a'}]}],
  'solution_variations': [{'id': 'main',
                           'label': 'Main line — 2...Kg5 (longest resistance)',
                           'intro': 'Main line: Black keeps the longest resistance. White restricts the '
                                    'king, brings the king up, and mates on g3 after six moves.',
                           'steps': [{'san': 'Qc6',
                                      'purpose': 'Restrict the king from a distance.',
                                      'explanation': 'The queen travels along the h1–a8 diagonal to c6. From '
                                                     'c6 it controls the whole sixth rank and the d5–e4 '
                                                     "diagonal. White's king on e3 already covers d4, e4 and "
                                                     "f4. Black's king on e5 is left with a single legal "
                                                     'move, so the queen restricts the king without standing '
                                                     'next to it. Principle: Restrict from a distance: keep '
                                                     "the queen out of the king's reach while covering the "
                                                     'squares around it.',
                                      'highlights': {'e5': 'cue-enemy',
                                                     'e3': 'cue-king',
                                                     'd4': 'cue-zone',
                                                     'e4': 'cue-zone',
                                                     'f4': 'cue-zone',
                                                     'd5': 'cue-zone',
                                                     'd6': 'cue-zone',
                                                     'e6': 'cue-zone',
                                                     'f6': 'cue-zone',
                                                     'c6': 'cue-key'},
                                      'arrows': [{'from': 'h1', 'to': 'c6', 'color': '#16834a'}]},
                                     {'san': 'Kf5',
                                      'purpose': 'Black has no choice.',
                                      'explanation': "Black's only legal reply is Kf5, moving toward the "
                                                     'kingside. Every other king move would step onto a '
                                                     'square covered by the queen or the white king.',
                                      'highlights': {'e3': 'cue-enemy',
                                                     'f5': 'cue-key',
                                                     'e4': 'cue-zone',
                                                     'f4': 'cue-zone'},
                                      'arrows': [{'from': 'e5', 'to': 'f5', 'color': '#c2410c'}]},
                                     {'san': 'Qd6',
                                      'purpose': 'Shrink the box.',
                                      'explanation': 'The queen moves along the sixth rank to d6. It now '
                                                     'covers e5, f4 and g3 as well as the rank, so the black '
                                                     'king on f5 has only two legal moves: Kg5 and Kg4. '
                                                     "Principle: Count the enemy king's legal moves after "
                                                     'every move. Each good move should reduce that number.',
                                      'highlights': {'f5': 'cue-enemy',
                                                     'e3': 'cue-king',
                                                     'e4': 'cue-zone',
                                                     'f4': 'cue-zone',
                                                     'e5': 'cue-zone',
                                                     'e6': 'cue-zone',
                                                     'f6': 'cue-zone',
                                                     'g6': 'cue-zone',
                                                     'd6': 'cue-key'},
                                      'arrows': [{'from': 'c6', 'to': 'd6', 'color': '#16834a'}]},
                                     {'san': 'Kg5',
                                      'purpose': 'Black keeps the longest resistance.',
                                      'explanation': 'Kg5 is the stronger of the two options: it prolongs '
                                                     'the defence, so the mate takes four more moves. After '
                                                     'Kg4 it takes three. The defensive variation follows '
                                                     'Kg4.',
                                      'highlights': {'e3': 'cue-enemy', 'g5': 'cue-key', 'f4': 'cue-zone'},
                                      'arrows': [{'from': 'f5', 'to': 'g5', 'color': '#c2410c'}]},
                                     {'san': 'Ke4',
                                      'purpose': 'Bring the king up.',
                                      'explanation': 'The white king steps to e4. Once the queen controls '
                                                     'the squares around the enemy king, the attacking king '
                                                     'can safely approach. Black now has three legal moves: '
                                                     'Kh5, Kh4 and Kg4. Principle: The king joins the attack '
                                                     'as soon as it is safe; it is the second attacking '
                                                     'piece, not a spectator.',
                                      'highlights': {'g5': 'cue-enemy',
                                                     'e4': 'cue-key',
                                                     'f4': 'cue-zone',
                                                     'f5': 'cue-zone',
                                                     'f6': 'cue-zone',
                                                     'g6': 'cue-zone',
                                                     'h6': 'cue-zone'},
                                      'arrows': [{'from': 'e3', 'to': 'e4', 'color': '#16834a'}]},
                                     {'san': 'Kg4',
                                      'purpose': 'Black stays on the g-file.',
                                      'explanation': 'Kg4 keeps the black king near the edge of the board, '
                                                     'where the mating net is easiest to build.',
                                      'highlights': {'e4': 'cue-enemy',
                                                     'g4': 'cue-key',
                                                     'f3': 'cue-zone',
                                                     'f4': 'cue-zone',
                                                     'f5': 'cue-zone'},
                                      'arrows': [{'from': 'g5', 'to': 'g4', 'color': '#c2410c'}]},
                                     {'san': 'Qg6+',
                                      'purpose': 'Check to drive the king to the edge.',
                                      'explanation': 'Qg6+ checks along the g-file. The check does not give '
                                                     'Black any new square: the king must move toward the '
                                                     'h-file, and it has only two replies, Kh4 and Kh3. '
                                                     'Principle: A check is most useful when it pushes the '
                                                     'king toward the edge without giving it new squares.',
                                      'highlights': {'g4': 'cue-enemy',
                                                     'e4': 'cue-king',
                                                     'f3': 'cue-zone',
                                                     'f4': 'cue-zone',
                                                     'f5': 'cue-zone',
                                                     'g5': 'cue-zone',
                                                     'h5': 'cue-zone',
                                                     'g6': 'cue-key'},
                                      'arrows': [{'from': 'd6', 'to': 'g6', 'color': '#16834a'}]},
                                     {'san': 'Kh4',
                                      'purpose': 'The king reaches the edge.',
                                      'explanation': 'Kh4 puts the black king on the h-file. The queen and '
                                                     'the white king now cover the squares around it.',
                                      'highlights': {'e4': 'cue-enemy', 'h4': 'cue-key'},
                                      'arrows': [{'from': 'g4', 'to': 'h4', 'color': '#c2410c'}]},
                                     {'san': 'Kf3',
                                      'purpose': 'Approach with the king, and keep Black a legal move.',
                                      'explanation': 'Kf3 covers g2, g3 and g4, so the king is ready to '
                                                     'protect the queen on g3. Black now has exactly one '
                                                     'legal move, Kh3. The position is not stalemate because '
                                                     'Black is not left without a move. Principle: Stalemate '
                                                     'is a draw: a king with no legal move and not in check. '
                                                     'Before the last check, make sure the enemy king still '
                                                     'has a legal reply.',
                                      'highlights': {'h4': 'cue-enemy',
                                                     'f3': 'cue-key',
                                                     'g3': 'cue-zone',
                                                     'g4': 'cue-zone',
                                                     'g5': 'cue-zone',
                                                     'h5': 'cue-zone'},
                                      'arrows': [{'from': 'e4', 'to': 'f3', 'color': '#16834a'}]},
                                     {'san': 'Kh3',
                                      'purpose': 'The only legal move.',
                                      'explanation': 'Black must play Kh3. Every other square is covered by '
                                                     'the queen or the white king.',
                                      'highlights': {'f3': 'cue-enemy',
                                                     'h3': 'cue-key',
                                                     'g2': 'cue-zone',
                                                     'g3': 'cue-zone',
                                                     'g4': 'cue-zone'},
                                      'arrows': [{'from': 'h4', 'to': 'h3', 'color': '#c2410c'}]},
                                     {'san': 'Qg3#',
                                      'purpose': 'Checkmate.',
                                      'explanation': 'Qg3 checks the king on h3. It cannot escape: g2 and h2 '
                                                     'are covered by the king on f3 and the queen, h4 and g4 '
                                                     'are covered by the queen, and Black cannot capture on '
                                                     'g3 because the white king protects it. Principle: '
                                                     'Queen and king mate: the queen gives check on the '
                                                     'square next to the enemy king, and the king protects '
                                                     'the queen so it cannot be captured.',
                                      'highlights': {'h3': 'cue-enemy',
                                                     'f3': 'cue-king',
                                                     'g2': 'cue-zone',
                                                     'h2': 'cue-zone',
                                                     'g4': 'cue-zone',
                                                     'h4': 'cue-zone',
                                                     'g3': 'cue-key'},
                                      'arrows': [{'from': 'g6', 'to': 'g3', 'color': '#16834a'}]}]},
                          {'id': 'defence',
                           'label': 'Defensive variation — 2...Kg4',
                           'intro': 'Defensive variation: Black heads for the h-file sooner. The mate '
                                    'arrives one move earlier, and the method stays the same.',
                           'steps': [{'san': 'Qc6',
                                      'purpose': 'Restrict the king from a distance.',
                                      'explanation': 'The same first idea as the main line: the queen on c6 '
                                                     'covers the sixth rank and the d5–e4 diagonal, leaving '
                                                     'the black king a single legal reply.',
                                      'highlights': {'e5': 'cue-enemy',
                                                     'e3': 'cue-king',
                                                     'd4': 'cue-zone',
                                                     'e4': 'cue-zone',
                                                     'f4': 'cue-zone',
                                                     'd5': 'cue-zone',
                                                     'd6': 'cue-zone',
                                                     'e6': 'cue-zone',
                                                     'f6': 'cue-zone',
                                                     'c6': 'cue-key'},
                                      'arrows': [{'from': 'h1', 'to': 'c6', 'color': '#16834a'}]},
                                     {'san': 'Kf5',
                                      'purpose': 'Black has no choice.',
                                      'explanation': "Black's only legal reply is Kf5.",
                                      'highlights': {'e3': 'cue-enemy',
                                                     'f5': 'cue-key',
                                                     'e4': 'cue-zone',
                                                     'f4': 'cue-zone'},
                                      'arrows': [{'from': 'e5', 'to': 'f5', 'color': '#c2410c'}]},
                                     {'san': 'Qd6',
                                      'purpose': 'Shrink the box.',
                                      'explanation': 'Qd6 leaves Black two legal moves, Kg5 and Kg4. This '
                                                     'variation follows the second of them.',
                                      'highlights': {'f5': 'cue-enemy',
                                                     'e3': 'cue-king',
                                                     'e4': 'cue-zone',
                                                     'f4': 'cue-zone',
                                                     'e5': 'cue-zone',
                                                     'e6': 'cue-zone',
                                                     'f6': 'cue-zone',
                                                     'g6': 'cue-zone',
                                                     'd6': 'cue-key'},
                                      'arrows': [{'from': 'c6', 'to': 'd6', 'color': '#16834a'}]},
                                     {'san': 'Kg4',
                                      'purpose': 'Black chooses the other route.',
                                      'explanation': 'Kg4 is the defensive choice. The king goes straight '
                                                     'toward the h-file, which is the edge. It is mated '
                                                     'sooner than after Kg5, but the method is the same: '
                                                     'restrict, check, and approach. Principle: Two '
                                                     'defences, one method. The attacker does not need to '
                                                     'change the plan when Black changes its route.',
                                      'highlights': {'e3': 'cue-enemy',
                                                     'g4': 'cue-key',
                                                     'f3': 'cue-zone',
                                                     'f4': 'cue-zone'},
                                      'arrows': [{'from': 'f5', 'to': 'g4', 'color': '#c2410c'}]},
                                     {'san': 'Qg6+',
                                      'purpose': 'Check along the g-file.',
                                      'explanation': "Qg6+ checks again. Black's king has two replies, Kh4 "
                                                     'and Kh3.',
                                      'highlights': {'g4': 'cue-enemy',
                                                     'e3': 'cue-king',
                                                     'f3': 'cue-zone',
                                                     'f4': 'cue-zone',
                                                     'f5': 'cue-zone',
                                                     'g5': 'cue-zone',
                                                     'h5': 'cue-zone',
                                                     'g6': 'cue-key'},
                                      'arrows': [{'from': 'd6', 'to': 'g6', 'color': '#16834a'}]},
                                     {'san': 'Kh4',
                                      'purpose': 'The king moves to the edge.',
                                      'explanation': 'Black chooses Kh4, moving onto the h-file.',
                                      'highlights': {'e3': 'cue-enemy', 'h4': 'cue-key'},
                                      'arrows': [{'from': 'g4', 'to': 'h4', 'color': '#c2410c'}]},
                                     {'san': 'Kf2',
                                      'purpose': 'Use the king from f2.',
                                      'explanation': 'Kf2 covers g3, g2 and g1, so the king is ready to '
                                                     'protect the queen on g3. Black has exactly one legal '
                                                     'reply, Kh3. Checking that Black still has a legal move '
                                                     'is what keeps the game from stalemate. Principle: '
                                                     "Choose the king square that protects the queen's "
                                                     'mating square.',
                                      'highlights': {'h4': 'cue-enemy',
                                                     'f2': 'cue-key',
                                                     'g3': 'cue-zone',
                                                     'g4': 'cue-zone',
                                                     'g5': 'cue-zone',
                                                     'h5': 'cue-zone'},
                                      'arrows': [{'from': 'e3', 'to': 'f2', 'color': '#16834a'}]},
                                     {'san': 'Kh3',
                                      'purpose': 'The only legal move.',
                                      'explanation': 'Black must play Kh3. Every other square is covered.',
                                      'highlights': {'f2': 'cue-enemy',
                                                     'h3': 'cue-key',
                                                     'g2': 'cue-zone',
                                                     'g3': 'cue-zone'},
                                      'arrows': [{'from': 'h4', 'to': 'h3', 'color': '#c2410c'}]},
                                     {'san': 'Qg3#',
                                      'purpose': 'Checkmate.',
                                      'explanation': 'Qg3 checkmates. The king on f2 protects g3, so Black '
                                                     'cannot capture the queen, and g2, h2, h4 and g4 are '
                                                     'all covered. Principle: Queen and king mate: the king '
                                                     'protects the queen, so the queen cannot be captured on '
                                                     'its mating square.',
                                      'highlights': {'h3': 'cue-enemy',
                                                     'f2': 'cue-king',
                                                     'g2': 'cue-zone',
                                                     'h2': 'cue-zone',
                                                     'g4': 'cue-zone',
                                                     'h4': 'cue-zone',
                                                     'g3': 'cue-key'},
                                      'arrows': [{'from': 'g6', 'to': 'g3', 'color': '#16834a'}]}]}],
  'prompt_x_standard': 'Complete main line and defensive variation with a move-by-move explanation for every '
                       'move.'}]

# Module headings are derived from the lesson list, so the counts always match it.
def _module_summary(lessons):
    order = []
    counts = {}
    for lesson in lessons:
        name = lesson["module"]
        if name not in counts:
            order.append(name)
            counts[name] = 0
        counts[name] += 1
    return [{"name": name, "count": counts[name]} for name in order]


MODULES = _module_summary(LESSONS)

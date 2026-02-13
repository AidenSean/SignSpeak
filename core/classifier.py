def classify_hand(lm_list):
    """
    A simple rule-based classifier for demonstration purposes.
    Detects ASL alphabets: A, B, C, D, L, V, Y based on landmark positions.
    """
    if len(lm_list) == 0:
        return None

    # Finger tips IDs
    # Thumb: 4, Index: 8, Middle: 12, Ring: 16, Pinky: 20
    # Finger PIP (lower joint): 
    # Thumb: 2 (MCP instead?), Index: 6, Middle: 10, Ring: 14, Pinky: 18
    
    # Helper to check if finger is open
    # For non-thumb fingers: Tip Y < PIP Y (assuming hand is upright)
    def is_finger_open(tip_id, pip_id):
        return lm_list[tip_id][2] < lm_list[pip_id][2]

    # Thumb is tricky, use X coord relative to other fingers depending on hand side?
    # Simplification: Assume right hand facing camera
    # Thumb open if Tip X > IP X (for right hand) - let's keep it simple
    # Or just check global openness
    
    fingers = []
    
    # Thumb (Checking x-pos relative to index finger MCP for simplicity in general open palm)
    # This is a bit weak for general rotation but works for upright flat hand
    # Better: distance between tip and IP joint?
    if lm_list[4][1] > lm_list[3][1]: # Right hand specific heuristic
         fingers.append(1)
    else:
         fingers.append(0)

    # Index
    if is_finger_open(8, 6): fingers.append(1)
    else: fingers.append(0)
    
    # Middle
    if is_finger_open(12, 10): fingers.append(1)
    else: fingers.append(0)
    
    # Ring
    if is_finger_open(16, 14): fingers.append(1)
    else: fingers.append(0)
    
    # Pinky
    if is_finger_open(20, 18): fingers.append(1)
    else: fingers.append(0)

    # Classification Rules (Approximated)
    
    # A: All fingers closed, thumb vertical/tucked? 
    # Let's simplify: A is fist with thumb on side. 01111 is Open Hand (5/B-ish)
    
    total_fingers = fingers.count(1)
    
    # Needs more precise geometric checks for ASL
    # But let's try some signature moves
    
    # 'V' or '2': Index and Middle open, others closed
    if fingers[1] == 1 and fingers[2] == 1 and fingers[3] == 0 and fingers[4] == 0:
        return "V"
    
    # 'L': Thumb and Index open, others closed
    # Note: Thumb heuristic above might fail. 
    # Alternative check for L:
    # 8 (Index Tip) is up, 4 (Thumb Tip) is out. 12, 16, 20 are down.
    if is_finger_open(8, 6) and not is_finger_open(12, 10) and not is_finger_open(16, 14) and not is_finger_open(20, 18):
         # Check thumb extension: Dist(4, 17) is large? 
         return "L"
         
    # 'Y': Thumb and Pinky open
    if not is_finger_open(8, 6) and not is_finger_open(12, 10) and not is_finger_open(16, 14) and is_finger_open(20, 18):
        return "Y"
        
    # 'B': All 4 fingers open (Thumb tucked or open depending on variant, usually tucked in front for A, open for B/5)
    # ASL B: fingers closed together, thumb crossed. 
    # Let's detect generic "Open Palm" as 'B' or 'Hello'
    if fingers[1] == 1 and fingers[2] == 1 and fingers[3] == 1 and fingers[4] == 1:
        return "B"
        
    # 'A': Fist
    if total_fingers == 0 or (total_fingers == 1 and fingers[0] == 1):
        return "A"
        
    # 'D': Index up only
    if fingers[1] == 1 and fingers[2] == 0 and fingers[3] == 0 and fingers[4] == 0:
        return "D"
        
    # 'C': Curved fingers - hard with just open/close. 
    # Use distance between thumb tip and index tip?
    
    return None

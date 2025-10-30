# social.py
import logging

def post_to_x(text):
    logging.info(f"[X POST] {text}")
    return True

def post_to_facebook(text):
    logging.info(f"[Facebook POST] {text}")
    return True


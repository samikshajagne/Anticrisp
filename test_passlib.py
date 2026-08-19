from passlib.context import CryptContext
import sys

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password[:64], hashed_password)

def get_password_hash(password):
    return pwd_context.hash(password[:64])


test_pass = "a" * 100
print(f"Testing with password length: {len(test_pass)}")
try:
    h = get_password_hash(test_pass)
    print("Hash successful")
    v = verify_password(test_pass, h)
    print(f"Verify successful: {v}")
except Exception as e:
    print(f"Operation failed: {e}")

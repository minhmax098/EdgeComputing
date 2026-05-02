from ecies.utils import generate_eth_key
from ecies import encrypt, decrypt
import binascii

# 1. Tạo cặp khóa ECC (secp256k1)
eth_key = generate_eth_key()
priv_hex = eth_key.to_hex()                 # private key ở dạng hex string
pub_hex = eth_key.public_key.to_hex()       # public key ở dạng hex string

print("Public key (dùng để mã hóa):", pub_hex)
print("Private key (dùng để giải mã):", priv_hex)

# 2. Dữ liệu cần mã hóa (bytes)
plaintext = b"Hello ECC + Blockchain"
print("Plaintext:", plaintext)

# 3. Mã hóa bằng public key
ciphertext = encrypt(pub_hex, plaintext)
print("Ciphertext (hex):", binascii.hexlify(ciphertext))

# 4. Giải mã bằng private key
decrypted = decrypt(priv_hex, ciphertext)
print("Decrypted:", decrypted)

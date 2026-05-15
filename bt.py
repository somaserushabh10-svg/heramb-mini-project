import hashlib
import datetime
 
# -------- BLOCK CLASS --------
class Block:
    def __init__(self, index, data, previous_hash):
        self.index = index
        self.timestamp = str(datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        self.data = data
        self.previous_hash = previous_hash
        self.nonce = 0
        self.hash = self.create_hash()
 
    def create_hash(self):
        block_string = str(self.index) + self.timestamp + str(self.data) + self.previous_hash + str(self.nonce)
        return hashlib.sha256(block_string.encode()).hexdigest()
 
# -------- BLOCKCHAIN CLASS --------
class Blockchain:
    def __init__(self):
        self.chain = [self.create_genesis_block()]
 
    def create_genesis_block(self):
        return Block(0, "Genesis Block", "0")
 
    def add_block(self, data):
        prev_block = self.chain[-1]
        new_block = Block(len(self.chain), data, prev_block.hash)
        self.chain.append(new_block)
 
    def is_chain_valid(self):
        for i in range(1, len(self.chain)):
            current = self.chain[i]
            previous = self.chain[i - 1]
            if current.hash != current.create_hash():
                return False
            if current.previous_hash != previous.hash:
                return False
        return True
 
    def display_chain(self):
        print("\n" + "=" * 40)
        print("         BLOCKCHAIN LEDGER")
        print("=" * 40)
        for block in self.chain:
            print(f"\n  Block #{block.index}")
            print(f"  Timestamp     : {block.timestamp}")
            print(f"  Data          : {block.data}")
            print(f"  Hash          : {block.hash[:20]}...")
            print(f"  Previous Hash : {block.previous_hash[:20]}...")
            print("  " + "-" * 36)
        print(f"\n  Total Blocks  : {len(self.chain)}")
        print(f"  Chain Valid   : {'✅ Yes' if self.is_chain_valid() else '❌ No'}")
        print("=" * 40)
 
# -------- HASH FUNCTION --------
def hash_identity(name, user_id):
    name = name.strip().lower()
    user_id = user_id.strip().lower()
    if not name or not user_id:
        raise ValueError("Name and ID cannot be empty.")
    identity = name + "|" + user_id
    return hashlib.sha256(identity.encode()).hexdigest()
 
# -------- VERIFY FUNCTION --------
def verify_identity(blockchain, identity_hash):
    for block in blockchain.chain[1:]:
        if block.data == identity_hash:
            return block.index, block.timestamp
    return None, None
 
# -------- MAIN PROGRAM --------
if __name__ == "__main__":
    blockchain = Blockchain()
 
    while True:
        print("\n" + "=" * 30)
        print("    IDENTITY BLOCKCHAIN SYSTEM")
        print("=" * 30)
        print("  1. Add Identity")
        print("  2. Verify Identity")
        print("  3. Show Blockchain")
        print("  4. Validate Chain")
        print("  5. Exit")
        print("=" * 30)
        choice = input("  Enter your choice: ").strip()
 
        # -------- ADD IDENTITY --------
        if choice == "1":
            while True:
                print("\n--- Add Identity ---")
                name = input("Enter name: ").strip()
                user_id = input("Enter ID: ").strip()
                try:
                    identity_hash = hash_identity(name, user_id)
                    blockchain.add_block(identity_hash)
                    print(f"✅ Identity for '{name}' added at Block #{len(blockchain.chain) - 1}!")
                except ValueError as e:
                    print(f"⚠️  Error: {e}")
                cont = input("Add another identity? (yes/no): ").strip().lower()
                if cont != "yes":
                    break
 
        # -------- VERIFY IDENTITY --------
        elif choice == "2":
            while True:
                print("\n--- Verify Identity ---")
                name = input("Enter name: ").strip()
                user_id = input("Enter ID: ").strip()
                try:
                    identity_hash = hash_identity(name, user_id)
                    block_index, timestamp = verify_identity(blockchain, identity_hash)
                    if block_index is not None:
                        print(f"✅ Identity Verified! Found in Block #{block_index} at {timestamp}")
                    else:
                        print("❌ Identity NOT found in the blockchain!")
                except ValueError as e:
                    print(f"⚠️  Error: {e}")
                cont = input("Verify another identity? (yes/no): ").strip().lower()
                if cont != "yes":
                    break
 
        # -------- DISPLAY BLOCKCHAIN --------
        elif choice == "3":
            blockchain.display_chain()
 
        # -------- VALIDATE CHAIN --------
        elif choice == "4":
            if blockchain.is_chain_valid():
                print("\n✅ Blockchain is intact and untampered.")
            else:
                print("\n❌ Blockchain integrity check FAILED!")
 
        # -------- EXIT --------
        elif choice == "5":
            print("\nExiting system... 👋 Goodbye!")
            break
 
        else:
            print("❌ Invalid choice! Please enter 1–5.")
 
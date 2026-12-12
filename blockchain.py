from block import Block


class Blockchain:

    difficulty = 4

    def __init__(self):

        self.chain = []
        self.pending_transactions = []

        self.create_genesis_block()

    # -------------------------------------------------------
    # Genesis Block
    # -------------------------------------------------------

    def create_genesis_block(self):

        genesis = Block(
            index=0,
            transactions=[],
            previous_hash="0"
        )

        self.chain.append(genesis)

    # -------------------------------------------------------

    @property
    def last_block(self):
        return self.chain[-1]

    # -------------------------------------------------------
    # Ajouter une transaction signée
    # -------------------------------------------------------

    def add_transaction(self, transaction, public_key):

        # Vérifier la signature

        if not transaction.verify_signature(public_key):

            return False, "Invalid transaction signature."

        self.pending_transactions.append(transaction)

        return True, "Transaction added successfully."

    # -------------------------------------------------------
    # Proof Of Work
    # -------------------------------------------------------

    def proof_of_work(self, block):

        block.nonce = 0

        computed_hash = block.calculate_hash()

        while not computed_hash.startswith(
                "0" * Blockchain.difficulty):

            block.nonce += 1

            computed_hash = block.calculate_hash()

        return computed_hash

    # -------------------------------------------------------

    def is_valid_proof(self, block, block_hash):

        return (

                block_hash.startswith(
                    "0" * Blockchain.difficulty)

                and

                block_hash == block.calculate_hash()

        )

    # -------------------------------------------------------

    def add_block(self, block, proof):

        if block.previous_hash != self.last_block.hash:

            return False

        if not self.is_valid_proof(block, proof):

            return False

        block.hash = proof

        self.chain.append(block)

        return True

    # -------------------------------------------------------
    # Mining
    # -------------------------------------------------------

    def mine(self):

        if len(self.pending_transactions) == 0:

            return False

        transactions = []

        for tx in self.pending_transactions:

            transactions.append(tx.to_dict())

        new_block = Block(

            index=len(self.chain),

            transactions=transactions,

            previous_hash=self.last_block.hash

        )

        proof = self.proof_of_work(new_block)

        self.add_block(new_block, proof)

        self.pending_transactions = []

        return new_block.index

    # -------------------------------------------------------
    # Validation
    # -------------------------------------------------------

    def check_chain_validity(self):

        previous_hash = "0"

        for block in self.chain:

            current_hash = block.hash

            if current_hash != block.calculate_hash():

                return False

            if block.previous_hash != previous_hash:

                return False

            previous_hash = current_hash

        return True
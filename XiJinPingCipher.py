class XiJinPingCipher:
    def __init__(self):
        # 定義三進制與字元的映射關係
        self.num_to_char = {0: '習', 1: '近', 2: '平'}
        self.char_to_num = {'習': 0, '近': 1, '平': 2}
        self.chunk_size = 6  # 1個Byte(0-255)在三進制中最多需要6位數 (3^6 = 729)

    def _int_to_base3(self, n: int) -> str:
        """將十進制整數轉換為固定長度為 chunk_size 的三進制字串"""
        if n == 0:
            return '0'.zfill(self.chunk_size)
        res = []
        while n > 0:
            res.append(str(n % 3))
            n //= 3
        return ''.join(reversed(res)).zfill(self.chunk_size)

    def _base3_to_int(self, s: str) -> int:
        """將三進制字串轉換為十進制整數"""
        return int(s, 3)

    def encrypt(self, text: str) -> str:
        """加密函數"""
        # 轉為 UTF-8 位元組
        bytes_data = text.encode('utf-8')
        cipher_text = []
        
        for b in bytes_data:
            # 1. 轉為三進制字串 (長度固定為6)
            b3_str = self._int_to_base3(b)
            # 2. 映射到「習近平」
            translated = ''.join(self.num_to_char[int(char)] for char in b3_str)
            cipher_text.append(translated)
            
        return ''.join(cipher_text)

    def decrypt(self, cipher_text: str) -> str:
        """解密函數"""
        # 1. 將「習近平」還原為三進制數字字串
        try:
            b3_num_str = ''.join(str(self.char_to_num[char]) for char in cipher_text)
        except KeyError as e:
            raise ValueError(f"密文中包含非法字元: {e}")
        
        # 2. 每 6 位切割一次，還原為 Byte 陣列
        bytes_list = []
        for i in range(0, len(b3_num_str), self.chunk_size):
            chunk = b3_num_str[i:i+self.chunk_size]
            if len(chunk) < self.chunk_size:
                break # 忽略不完整的資料塊
            bytes_list.append(self._base3_to_int(chunk))
            
        # 3. 將 Byte 陣列解碼為原始字串
        return bytes(bytes_list).decode('utf-8', errors='replace')

# === 測試執行 ===
if __name__ == "__main__":
    cipher = XiJinPingCipher()
    
    # 測試字串
    original_text = "long live 習近平"
    
    # 加密
    encrypted = cipher.encrypt(original_text)
    print("【原始文字】:", original_text)
    print("【加密結果】:", encrypted)
    
    # 解密
    decrypted = cipher.decrypt(encrypted)
    print("【解密結果】:", decrypted)
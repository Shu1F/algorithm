class DocumentVersions:
    def __init__(self):
        self.drafts = {}
        self.versions = {}
        
    def create(self, doc_id, text):
        if doc_id == "" or doc_id in self.drafts:
            return False
        self.drafts[doc_id] = text
        return True
    
    def edit(self, doc_id, text):
        if doc_id not in self.drafts or doc_id == "":
            return False
        self.drafts[doc_id] = text
        return True

    def save_version(self, doc_id):
        if (
            doc_id not in self.drafts
            or self.drafts[doc_id] == ""
        ):
            return None
        
        draft = self.drafts[doc_id]
        
        if doc_id not in self.versions:
            self.versions[doc_id] = []

        history = self.versions[doc_id]

        if history and history[-1][-1] == draft:
            return None
        
        version_num = len(history) + 1
        history.append((version_num, draft))

        return version_num
    
    def restore_draft(self, doc_id, version):
        history = self.versions.get(doc_id, [])
        if not 1 <= version <= len(history):
            return False
        
        self.drafts[doc_id] = history[version - 1][1]
        return True
    
    def history(self, doc_id):
        if doc_id not in self.drafts: return None
        return list(self.versions.get(doc_id, []))
    
def main():
    docs = DocumentVersions()

    assert docs.create("guide", "") is True
    assert docs.history("guide") == []
    assert docs.save_version("guide") is None

    assert docs.edit("guide", "初稿") is True
    # print(docs.save_version("guide"))
    assert docs.save_version("guide") == 1
    assert docs.save_version("guide") is None

    assert docs.edit("guide", "改訂稿") is True
    assert docs.save_version("guide") == 2

    assert docs.restore_draft("guide", 99) is False
    assert docs.save_version("guide") is None
    assert docs.restore_draft("guide", 1) is True
    assert docs.history("guide") == [(1, "初稿"), (2, "改訂稿")]
    assert docs.save_version("guide") == 3

    snapshot = docs.history("guide")
    snapshot.clear()
    assert docs.history("guide") == [(1, "初稿"), (2, "改訂稿"), (3, "初稿")]

    assert docs.create("notes", "メモ") is True
    assert docs.save_version("notes") == 1
    assert docs.history("missing") is None

    print("公開テスト通過")


if __name__ == "__main__":
    main()
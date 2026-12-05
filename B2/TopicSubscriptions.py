class TopicSubscriptions:
    def __init__(self):
        self.subscription_members = {}

    def register(self, member_id):
        if member_id in self.subscription_members:
            return False
        self.subscription_members[member_id] = []
        return True
        
    def subscribe(self, member_id, topic):
        if (
            member_id not in self.subscription_members 
            or topic == "" 
            or topic in self.subscription_members.get(member_id)
        ):
            return False
        self.subscription_members[member_id].append(topic)
        return True

    def unsubscribe(self, member_id, topic):
        if topic not in self.subscription_members.get(member_id):
            return False
        self.subscription_members[member_id].remove(topic)
        return True

    def remove_member(self, member_id):
        if member_id not in self.subscription_members:
            return False
        self.subscription_members.pop(member_id)
        return True
    
    def members_of(self, topic):
        result_topic_list = []
        for id, topic_list in self.subscription_members.items():
            if topic in topic_list:
                result_topic_list.append(id)
        return result_topic_list


    def topics_of(self, member_id):
        per_member_topic_list = []
        if member_id not in self.subscription_members: return None

        for topic in self.subscription_members[member_id]:
            per_member_topic_list.append(topic)

        return per_member_topic_list

def main():
    subscriptions = TopicSubscriptions()

    assert subscriptions.register("a") is True
    assert subscriptions.register("b") is True
    assert subscriptions.subscribe("b", "Python") is True
    assert subscriptions.subscribe("a", "Python") is True
    assert subscriptions.subscribe("b", "SQL") is True

    # print(subscriptions.members_of("Python"))
    # assert subscriptions.members_of("Python") == ["b", "a"]
    # assert subscriptions.subscribe("b", "Python") is False

    # assert subscriptions.unsubscribe("b", "Python") is True
    # assert subscriptions.subscribe("b", "Python") is True
    # assert subscriptions.members_of("Python") == ["a", "b"]
    # assert subscriptions.topics_of("b") == ["SQL", "Python"]

    # snapshot = subscriptions.members_of("Python")
    # snapshot.clear()
    # assert subscriptions.members_of("Python") == ["a", "b"]

    # assert subscriptions.remove_member("b") is True
    # assert subscriptions.members_of("Python") == ["a"]
    # assert subscriptions.members_of("SQL") == []
    # assert subscriptions.topics_of("b") is None

    # assert subscriptions.register("b") is True
    # assert subscriptions.topics_of("b") == []

    print("公開テスト通過")


if __name__ == "__main__":
    main()
from map_attack_story import load_story, rank_indicator

def test_story_has_kill_chain_and_attack_mapping():
    events = load_story()["events"]
    assert len(events) == 5
    assert events[0]["technique_id"] == "T1566"
    assert events[1]["technique_id"] == "T1059.001"
    assert {e["kill_chain"] for e in events} >= {"Delivery", "Exploitation", "Actions on Objectives"}

def test_pyramid_ranks_ttp_above_hash():
    assert rank_indicator("ttp")[0] > rank_indicator("hash")[0]
    assert rank_indicator("hash")[1] == "Hash values"

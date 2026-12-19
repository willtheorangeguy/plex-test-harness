from seed import wait, xml

wait("claim", lambda: xml("/identity").get("claimed") == "1")

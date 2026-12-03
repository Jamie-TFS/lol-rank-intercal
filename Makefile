rank: rank.i
	ick rank.i

test: rank
	python3 tools/test.py

clean:
	rm -f rank rank.c

.PHONY: test clean

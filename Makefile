year?=$(shell date +%Y)
day?=$(shell date +%d)
RUN:=uv run

foo:
	@echo $(year) $(day)

setup:
	uv venv
	uv pip install -r requirements.txt

$(year):
	mkdir -p $@

$(year)/dec$(day).py:
	$(RUN) helpers/newday.py --year=$(year) --day=$(day)
# 	cp templates/decXX.py $@

$(year)/dec$(day)_test.txt:
	cp templates/decXX_test.txt $@

$(year)/dec$(day).txt:
	$(RUN) $(year)/reader.py --year=$(year) --day=$(day)


today: $(year) $(year)/dec$(day).py $(year)/dec$(day)_test.txt $(year)/dec$(day).txt
	code $(year)/dec$(day).py $(year)/dec$(day)_test.txt
	@echo "Today's file is $(year)/dec$(day).py"

.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1114 demo
grafico:
	./bin/ara1114 grafico assets/grafico.svg
serve:
	./bin/ara1114 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1114 grafico /tmp/ara1114-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1114-grafico-check.svg
	./bin/ara1114 demo > /dev/null
	./bin/ara1114 plan exemplo/plano.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +

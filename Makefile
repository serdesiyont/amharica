PREFIX ?= /usr
DATADIR ?= $(PREFIX)/share
DESTDIR ?=

APPDIR = $(DESTDIR)$(DATADIR)/amharic-x
COMPDIR = $(DESTDIR)$(DATADIR)/ibus/component

.PHONY: test install uninstall

test:
	python3 -m unittest -v

install:
	install -Dm644 mapping.py $(APPDIR)/mapping.py
	install -Dm644 engine.py $(APPDIR)/engine.py
	install -d $(COMPDIR)
	sed 's|@DATADIR@|$(DATADIR)|g' amharic-x.xml.in > $(COMPDIR)/amharic-x.xml
	chmod 644 $(COMPDIR)/amharic-x.xml

uninstall:
	rm -rf $(APPDIR)
	rm -f $(COMPDIR)/amharic-x.xml

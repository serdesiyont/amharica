VERSION ?= 0.1.0
PREFIX ?= /usr
DATADIR ?= $(PREFIX)/share
DESTDIR ?=

APPDIR = $(DESTDIR)$(DATADIR)/amharica
COMPDIR = $(DESTDIR)$(DATADIR)/ibus/component

.PHONY: test install uninstall

test:
	python3 -m unittest -v

install:
	install -Dm644 mapping.py $(APPDIR)/mapping.py
	install -Dm644 engine.py $(APPDIR)/engine.py
	install -d $(COMPDIR)
	sed -e 's|@DATADIR@|$(DATADIR)|g' -e 's|@VERSION@|$(VERSION)|g' amharica.xml.in > $(COMPDIR)/amharica.xml
	chmod 644 $(COMPDIR)/amharica.xml

uninstall:
	rm -rf $(APPDIR)
	rm -f $(COMPDIR)/amharica.xml

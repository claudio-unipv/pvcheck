"""ArgumentParser with Italian translation."""

import argparse
import sys

import i18n

_ = i18n.translate


def _ngettext(singular, plural, n):
    return _(singular if n == 1 else plural)


# argparse looks up every user-facing message through its module-level
# `_` and `ngettext` at call time.  Routing them to pvcheck's translator
# localizes help, usage and error messages without overriding any of
# argparse's private methods.
argparse._ = _
argparse.ngettext = _ngettext


class ArgParser(argparse.ArgumentParser):

    def __init__(self, *args, version=None, **kwargs):
        super().__init__(*args, **kwargs)
        # Kept for backward compatibility with the old `version=` argument.
        if version is not None:
            self.add_argument(
                '-v', '--version', action='version', version=version,
                help=_("show program's version number and exit"))

    def set_default_subparser(self, name, args=None):
        """
        Default subparser selection.

        name: is the name of the subparser to call by default
        args: if set is the argument list handed to parse_args()
        """
        argv = sys.argv[1:] if args is None else args
        if any(arg in ('-h', '--help') for arg in argv):
            return  # global help if no subparser
        if self._subparsers is None:
            return
        for action in self._subparsers._actions:
            if isinstance(action, argparse._SubParsersAction):
                if any(name in argv for name in action._name_parser_map):
                    return
        # insert default in first position, this implies no
        # global options without a sub_parsers specified
        if args is None:
            sys.argv.insert(1, name)
        else:
            args.insert(0, name)


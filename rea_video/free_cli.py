"""Public CLI for the Jeevan V edition; retains upstream command compatibility."""
import sys

def main():
    args = sys.argv[1:]
    if args and args[0] == 'flow':
        from .flow_workflow import main as flow
        return flow(args[1:])
    if not args or args == ['--help'] or args == ['-h']:
        print('REA Videos Free | maintained by Jeevan V\n  rea-videos-free flow --help   Credit-aware generation and assembly\n  Upstream analysis commands (also available as rea-video):\n')
        args = ['--lang', 'en', '--help']
    from .cli import main as upstream
    return upstream(args)

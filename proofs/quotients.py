from quotient import *
import json
def build():
    result={'observable_order':'w R E F G','old_labels':{i:{'phi':ph[i],'rooted_tree':pretty(trees[i])} for i in live},'quotients':{}}
    for b in (False,True):
        tests,c,tab=compact(b)
        result['quotients']['response' if b else 'acceptance']={'probes':tests,'classes':c,'dead':c[-1],'atom':c[0],'roots':sorted({c[i] for i in roots}),'rules':[[ix,k] for ix,k in sorted(tab.items())]}
    return result
if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('--check',action='store_true');args=p.parse_args()
    f=Path(__file__).with_name('quotient.json');obj=json.dumps(build(),sort_keys=True)
    if args.check:assert f.read_text()==obj
    else:f.write_text(obj)
    print('quotient data OK')

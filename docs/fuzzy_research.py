import binarySearchTree
import Levenshtein
import random
from multiprocessing import Process, Manager, Lock, Value
import sys
import time
import yaml
# using https://pypi.org/project/python-Levenshtein/0.12.0/
# installed from https://www.lfd.uci.edu/~gohlke/pythonlibs/#python-levenshtein

# Hardcoded paths
source_file = "../readings_txt/M10_Automatically Assessing Crashes from Heap Overflows.txt"
excerpt_file = "../excerpts/M10_Automatically_Assessing_Crashes_from_Heap_Overflows.yaml"

def load_file(file_path):
    """Loads a text or YAML file and returns content as a list."""
    if file_path.endswith('.yaml'):
        with open(file_path, 'r', encoding='utf-8') as file:
            yaml_content = yaml.safe_load(file)
            excerpts = []
            for segment in yaml_content.values():
                excerpts.extend(segment.get('90_excr', []))
            return excerpts
    else:
        with open(file_path, 'r', encoding='utf-8') as file:
            return file.read().splitlines()

def search():
    print('loading source text...', end='')
    searchlist = load_file(source_file)
    print('done. (' + str(len(searchlist)) + ')')

    print('loading excerpt file...', end='')
    search_excerpts = load_file(excerpt_file)
    print('done. (' + str(len(search_excerpts)) + ')')

    tree = binarySearchTree.Tree()

    closest_match = None
    closest_start = -1
    closest_end = -1
    closest_distance = float('inf')

    print("beginning search...")
    begintime = time.process_time()

    for i in range(len(searchlist)):
        for searchstring in search_excerpts:
            ratio = 1 - Levenshtein.ratio(searchstring, searchlist[i])
            tree.insert(ratio, i)

            # Find character indices of the closest match
            current_text = searchlist[i]
            if len(current_text) >= len(searchstring):
                for j in range(len(current_text) - len(searchstring) + 1):
                    substring = current_text[j:j + len(searchstring)]
                    distance = Levenshtein.distance(searchstring, substring)
                    if distance < closest_distance:
                        closest_distance = distance
                        closest_match = current_text
                        closest_start = j
                        closest_end = j + len(searchstring)

    endtime = time.process_time()
    print("finished search. runtime: " + str(endtime - begintime) + " (" + str(endtime) + " - " + str(begintime) + ")")

    topten = tree.get(10)
    print('\ntop ten: (' + str(len(topten)) + ')')
    for i in range(len(topten)):
        print(str(i + 1) + ': ' + searchlist[topten[i].val] + ' (ratio: ' + str(1 - topten[i].key) + ')')

    # Print closest match details
    if closest_match:
        print("\nClosest Match Details:")
        print(f"Text: {closest_match}")
        print(f"Start Index: {closest_start}")
        print(f"End Index: {closest_end}")
        print(f"Levenshtein Distance: {closest_distance}")
    else:
        print("\nNo match found.")

def dbSearch(db1, db2, min, threadcount):
    threads = []
    manager = Manager()
    lists = []
    step = int(len(db1) / threadcount)
    initial = 0
    for i in range(threadcount):
        end = step * (i + 1)
        lists.append(manager.list())
        threads.append(Process(target=dbSearchProcess, args=(db1[initial:end], db2, lists[i], min, initial)))
        threads[i].start()
        initial = end

    for i in range(len(threads)):
        threads[i].join()

    results = []
    for i in range(len(lists)):
        for j in range(len(lists[i])):
            results = results + lists[i][j]

    # Find the closest match with indices
    closest_result = None
    closest_distance = float('inf')
    for res in results:
        if len(res) > 0:
            if res[0] < closest_distance:
                closest_distance = res[0]
                closest_result = res

    # Output the closest match details
    if closest_result:
        closest_text = db1[closest_result[1]]
        closest_start = closest_result[3]
        closest_end = closest_result[4]
        print("\nClosest Match Details:")
        print(f"Text: {closest_text}")
        print(f"Start Index: {closest_start}")
        print(f"End Index: {closest_end}")
        print(f"Levenshtein Distance: {closest_distance}")
    else:
        print("\nNo match found.")

    return results

def dbSearchProcess(db1, db2, list, min, initial):
    templist = []
    for j in range(len(db1)):
        jlist = []
        for i in range(len(db2)):
            ratio = Levenshtein.ratio(db1[j], db2[i])
            if ratio >= min:
                # Find the best matching substring
                best_distance = float('inf')
                best_start = -1
                best_end = -1
                text1 = db1[j]
                text2 = db2[i]
                if len(text1) >= len(text2):
                    for k in range(len(text1) - len(text2) + 1):
                        substring = text1[k:k + len(text2)]
                        distance = Levenshtein.distance(text2, substring)
                        if distance < best_distance:
                            best_distance = distance
                            best_start = k
                            best_end = k + len(text2)
                jlist.append([best_distance, j + initial, i, best_start, best_end])

        jlist.sort(key=lambda x: x[0], reverse=False)
        for i in range(len(jlist)):
            templist.append(jlist[i])
    list.append(templist)

def startSearch(threadcount, min):
    print('loading source text...', end='', flush=True)
    db1 = load_file(source_file)
    print('done. (' + str(len(db1)) + ')')

    print('loading excerpt file...', end='', flush=True)
    db2 = load_file(excerpt_file)
    print('done. (' + str(len(db2)) + ')')

    begintime = time.time()

    results = dbSearch(db1, db2, min, threadcount)

    endtime = time.time()

    print("done.")
    for i in range(len(results)):
        if len(results[i]) > 0:
            print('[' + str(i) + '](' + str(results[i][0]) + '):', '[' + str(db1[results[i][1]]) + ']', '[' + str(db2[results[i][2]]) + ']')
        else:
            print('[' + str(i) + '](-1):>NO MATCH')
    print("finished search. runtime: " + str(endtime - begintime) + " (" + str(endtime) + " - " + str(begintime) + ")")

if __name__ == '__main__':
    fuzzy = sys.modules[__name__]
    commands = ['help']
    dashcommands = ['t', 'm']
    threads = 4
    method = 0
    minimum = 0.6
    help = False
    if len(sys.argv) > 1:
        for i in range(1, len(sys.argv)):
            if sys.argv[i] in commands:
                if sys.argv[i] == commands[0]:
                    help = True
            elif sys.argv[i][0] == '-' and sys.argv[i][1:] in dashcommands and len(sys.argv) > i + 1:
                if sys.argv[i][1:] == dashcommands[0]:
                    threads = int(sys.argv[i + 1])
                    i = i + 1
                if sys.argv[i][1:] == dashcommands[1]:
                    minimum = int(sys.argv[i + 1])
                    i = i + 1
            elif hasattr(fuzzy, sys.argv[i]):
                method = getattr(fuzzy, sys.argv[i])
        if help:
            print("-t [number]  - specifies number of threads to use in multisearch\nsearch       - specifies to use the single-threaded search function")
        elif not method == 0:
            method(threads)
        else:
            startSearch(threads, minimum)
    else:
        startSearch(threads, minimum)

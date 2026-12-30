import sys
from PyQt5.QtWidgets import QApplication, QColorDialog, QMainWindow, QSplitter, QTreeWidget, QSpacerItem, QSizePolicy, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox, QScrollBar, QHeaderView, QMenu, QGridLayout
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational, expand, simplify, integrate
import random
import math
from sympy import Rational
from fractions import Fraction as frac
from random import randint
from PyQt5.QtGui import QTextCursor
from PyQt5.QtGui import QFont
import hashlib
import uuid
import os
from sympy import symbols, Eq, solve
import numpy as np
from PyQt5.QtGui import QIcon
from math import factorial
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QTextDocument
from subprocess import run, CalledProcessError
import shutil
from PyQt5.QtWidgets import QProgressBar
from docx import Document
from PyQt5 import QtGui
import re
import pandas as pd
from PyQt5.QtGui import QPixmap
import subprocess
import platform
import json
from decimal import Decimal, ROUND_HALF_UP
from PyQt5.QtWidgets import QComboBox, QPushButton, QVBoxLayout, QWidget
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QSpinBox, QTreeWidget, QTreeWidgetItem, QCheckBox, QTextEdit, QPushButton, QHBoxLayout
from random import randint, choice, shuffle
from sympy import latex
from fractions import Fraction
from collections import Counter
from random import sample
import shutil
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidget, QTableWidgetItem, QVBoxLayout, QWidget
from PyQt5.QtCore import Qt
import qrcode
import json
import glob
import os
import platform
import subprocess
import hashlib
import base64
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (QApplication, QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox)
from sympy import symbols, solve, Lt
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)


def _fmt_dec(val):
    s = format(val.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')


def _p1_wrap(noidungcauhoi, da, ds, loigiai):
    seen = {da}
    unique_ds = []
    for d in ds:
        if d not in seen:
            seen.add(d)
            unique_ds.append(d)
    assert len(unique_ds) == 3, 'Expected 3 distinct distractors'
    list_1 = ['\\True ' + da] + unique_ds
    random.shuffle(list_1)
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n\\choice \n' +
            '{' + str(list_1[0]) + '}\n' +
            '{' + str(list_1[1]) + '}\n' +
            '{' + str(list_1[2]) + '}\n' +
            '{' + str(list_1[3]) + '}\n' +
            '\\loigiai{' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')

def bt_dang18_p1_b5_c9_ds6(self):
    # Follow Bài 9.28 style: count non-overlapping blocks of three consecutive N from left to right!
    # Or make blocks unambiguously separated by S so overlapping vs non-overlapping give the EXACT same count!
    while True:
        # Construct 6 chunks separated by S, with 2 or 3 chunks being NNN!
        n_hits = random.choice([2, 3])
        chunks = ['NNN'] * n_hits + [random.choice(['N', 'NN', 'S', 'NS']) for _ in range(4)]
        random.shuffle(chunks)
        s = 'S'.join(chunks)
        if 15 <= len(s) <= 22:
            break
    ans = n_hits
    da = '$%d$ điểm' % ans
    ds = ['$%d$ điểm' % k for k in [1, 2, 3, 4] if k != ans][:3]
    spaced = ' '.join(list(s))
    noidungcauhoi = 'Tung một đồng xu nhiều lần liên tiếp và ghi lại kết quả ($S$: sấp, $N$: ngửa) như sau:\\\\\n%s.\\\\\nQuy ước mỗi cụm gồm đúng $3$ lần liên tiếp ra mặt $N$ (độc lập, tách biệt nhau) được tính $1$ điểm. Tổng số điểm đạt được là bao nhiêu?' % spaced
    loigiai = 'Quan sát dãy kết quả trên, có đúng $%d$ cụm gồm ba chữ $N$ đứng liên tiếp, nên tổng số điểm là $%d$ điểm.' % (ans, ans)
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)

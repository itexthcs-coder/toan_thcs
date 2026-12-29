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


def _build_tfn_content(noidungcauhoi, pairs):
    while True:
        chosen = [random.choice(p) for p in pairs]
        cnt = sum(1 for o, _ in chosen if o.startswith('\\True '))
        if 1 <= cnt <= 3:
            break
    random.shuffle(chosen)
    sa = [o for o, _ in chosen]
    ss = [lg for _, lg in chosen]
    return ('\\begin{minipage}{\\textwidth} \n'
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n'
            '\\choiceTFn \n'
            '{' + str(sa[0]) + '}\n'
            '{' + str(sa[1]) + '}\n'
            '{' + str(sa[2]) + '}\n'
            '{' + str(sa[3]) + '}\n'
            '\\loigiai{ \n'
            '\\begin{enumEX}[a)]{1} \n'
            '\\item ' + str(ss[0]) + '\n'
            '\\item ' + str(ss[1]) + '\n'
            '\\item ' + str(ss[2]) + '\n'
            '\\item ' + str(ss[3]) + '\n'
            '\\end{enumEX}} \n'
            '\\end{ex}\n \\end{minipage}\n\n')

def bt_dang6_p2_b1_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'H', 'K', 'M', 'N', 'P', 'Q'], 4)
    pA, pB, pC, pD = pts[0], pts[1], pts[2], pts[3]
    pO = 'O'
    l1, l2 = random.sample(['a', 'b', 'd', 'm', 'n', 'x', 'y'], 2)
    noidungcauhoi = ('Cho hai đường thẳng phân biệt $%s$ và $%s$ cắt nhau tại điểm $%s$. Trên đường thẳng $%s$ lấy hai điểm $%s, %s$ khác $%s$; trên đường thẳng $%s$ lấy hai điểm $%s, %s$ khác $%s$.'
                     % (l1, l2, pO, l1, pA, pB, pO, l2, pC, pD, pO))
    pair1 = (
        ('\\True Ba điểm $%s, %s, %s$ thẳng hàng' % (pO, pA, pB),
         'Đúng. Vì $%s, %s, %s$ đều nằm trên đường thẳng $%s$ nên chúng thẳng hàng.' % (pO, pA, pB, l1)),
        ('Ba điểm $%s, %s, %s$ không thẳng hàng' % (pO, pA, pB),
         'Sai. Cả ba điểm $%s, %s, %s$ cùng thuộc đường thẳng $%s$ nên chúng thẳng hàng.' % (pO, pA, pB, l1)),
    )
    pair2 = (
        ('\\True Ba điểm $%s, %s, %s$ không thẳng hàng' % (pO, pA, pC),
         'Đúng. Hai đường thẳng phân biệt $%s$ và $%s$ chỉ cắt nhau tại điểm chung duy nhất $%s$. Vì $%s \\ne %s$ nên $%s \\notin %s$, do đó không có đường thẳng nào đi qua cả $%s, %s, %s$.' % (l1, l2, pO, pC, pO, pC, l1, pO, pA, pC)),
        ('Ba điểm $%s, %s, %s$ thẳng hàng' % (pO, pA, pC),
         'Sai. Đường thẳng đi qua $%s$ và $%s$ là đường thẳng $%s$, trong khi $%s \\in %s$ ($%s \\ne %s$) nên $%s \\notin %s$.' % (pO, pA, l1, pC, l2, pC, pO, pC, l1)),
    )
    pair3 = (
        ('\\True Hai đường thẳng $%s%s$ và $%s%s$ cắt nhau tại $%s$' % (pA, pB, pC, pD, pO),
         'Đúng. Đường thẳng $%s%s$ chính là đường thẳng $%s$, đường thẳng $%s%s$ chính là đường thẳng $%s$, nên chúng cắt nhau tại $%s$.' % (pA, pB, l1, pC, pD, l2, pO)),
        ('Hai đường thẳng $%s%s$ và $%s%s$ song song với nhau' % (pA, pB, pC, pD),
         'Sai. Đường thẳng $%s%s$ là đường thẳng $%s$, đường thẳng $%s%s$ là đường thẳng $%s$, chúng có điểm chung $%s$ nên cắt nhau.' % (pA, pB, l1, pC, pD, l2, pO)),
    )
    pair4 = (
        ('\\True Không có đường thẳng nào cùng đi qua cả ba điểm $%s, %s, %s$' % (pA, pC, pD),
         'Đúng. Đường thẳng duy nhất đi qua hai điểm $%s, %s$ là $%s$, mà $%s \\in %s$ ($%s \\ne %s$) nên $%s \\notin %s$, suy ra $%s, %s, %s$ không thẳng hàng.' % (pC, pD, l2, pA, l1, pA, pO, pA, l2, pA, pC, pD)),
        ('Có một đường thẳng đi qua cả bốn điểm $%s, %s, %s, %s$' % (pA, pB, pC, pD),
         'Sai. Nếu có một đường thẳng đi qua cả bốn điểm thì hai đường thẳng $%s$ và $%s$ đều đi qua bốn điểm đó, dẫn đến $%s$ và $%s$ trùng nhau, trái giả thiết.' % (l1, l2, l1, l2)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])

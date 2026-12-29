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

def bt_dang1_p2_b1_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'H', 'K', 'M', 'N', 'P', 'Q'], 4)
    pA, pB, pC, pD = pts[0], pts[1], pts[2], pts[3]
    l1, l2 = random.sample(['a', 'b', 'd', 'm', 'n', 'x', 'y'], 2)
    noidungcauhoi = ('Cho hai đường thẳng $%s, %s$ và bốn điểm phân biệt $%s, %s, %s, %s$ thỏa mãn: $%s \\in %s$; $%s \\in %s$; $%s \\notin %s$; $%s \\in %s$; $%s \\in %s$; $%s \\notin %s$.'
                     % (l1, l2, pA, pB, pC, pD, pA, l1, pB, l1, pC, l1, pA, l2, pC, l2, pB, l2))
    p1 = (
        ('\\True Đường thẳng $%s$ đi qua điểm $%s$ và không đi qua điểm $%s$' % (l1, pB, pC),
         'Đúng. Vì $%s \\in %s$ và $%s \\notin %s$ nên đường thẳng $%s$ đi qua điểm $%s$ và không đi qua điểm $%s$.' % (pB, l1, pC, l1, l1, pB, pC)),
        ('Đường thẳng $%s$ đi qua cả ba điểm $%s, %s, %s$' % (l1, pA, pB, pC),
         'Sai. Vì $%s \\notin %s$ nên đường thẳng $%s$ không đi qua điểm $%s$.' % (pC, l1, l1, pC)),
    )
    p2 = (
        ('\\True Hai đường thẳng $%s$ và $%s$ cắt nhau tại giao điểm $%s$' % (l1, l2, pA),
         'Đúng. Vì $%s \\in %s$ và $%s \\notin %s$ nên hai đường thẳng $%s, %s$ phân biệt. Mà $%s \\in %s$ và $%s \\in %s$ nên $%s$ là điểm chung duy nhất, tức là $%s$ và $%s$ cắt nhau tại $%s$.' % (pB, l1, pB, l2, l1, l2, pA, l1, pA, l2, pA, l1, l2, pA)),
        ('Hai đường thẳng $%s$ và $%s$ song song với nhau' % (l1, l2),
         'Sai. Vì điểm $%s$ cùng thuộc cả hai đường thẳng $%s$ và $%s$ nên chúng có điểm chung, không thể song song.' % (pA, l1, l2)),
    )
    p3 = (
        ('\\True Ba điểm $%s, %s, %s$ không thẳng hàng' % (pA, pB, pC),
         'Đúng. Vì đường thẳng duy nhất đi qua hai điểm phân biệt $%s, %s$ là đường thẳng $%s$, mà $%s \\notin %s$ nên không có đường thẳng nào cùng đi qua cả ba điểm $%s, %s, %s$.' % (pA, pB, l1, pC, l1, pA, pB, pC)),
        ('Ba điểm $%s, %s, %s$ thẳng hàng' % (pA, pB, pC),
         'Sai. Hai điểm $%s, %s$ xác định đường thẳng $%s$, trong khi $%s \\notin %s$ nên ba điểm $%s, %s, %s$ không thẳng hàng.' % (pA, pB, l1, pC, l1, pA, pB, pC)),
    )
    p4 = (
        ('\\True Đường thẳng $%s$ trùng với đường thẳng $%s%s$ và khác đường thẳng $%s%s$' % (l2, pA, pC, pA, pB),
         'Đúng. Vì $%s \\in %s, %s \\in %s$ nên đường thẳng $%s%s$ chính là đường thẳng $%s$; còn $%s%s$ là đường thẳng $%s$ phân biệt với $%s$.' % (pA, l2, pC, l2, pA, pC, l2, pA, pB, l1, l2)),
        ('Nếu $%s \\notin %s$ thì điểm $%s$ bắt buộc phải thuộc đường thẳng $%s$' % (pD, l1, pD, l2),
         'Sai. Một điểm không thuộc đường thẳng $%s$ có thể thuộc đường thẳng $%s$ hoặc không thuộc cả hai đường thẳng $%s$ và $%s$.' % (l1, l2, l1, l2)),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])

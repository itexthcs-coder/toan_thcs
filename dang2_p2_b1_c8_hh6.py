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

def bt_dang2_p2_b1_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'H', 'K', 'M', 'N', 'P', 'Q'], 4)
    pA, pB, pC, pD = pts[0], pts[1], pts[2], pts[3]
    d = random.choice(['d', 'm', 'a', 'b'])
    noidungcauhoi = ('Cho ba điểm phân biệt $%s, %s, %s$ cùng thuộc đường thẳng $%s$ và điểm $%s$ không thuộc đường thẳng $%s$.' % (pA, pB, pC, d, pD, d))
    p1 = (
        ('\\True Hai đường thẳng $%s%s$ và $%s%s$ trùng nhau' % (pA, pB, pB, pC),
         'Đúng. Vì ba điểm $%s, %s, %s$ cùng thuộc $%s$ nên các đường thẳng $%s%s$ và $%s%s$ đều chính là đường thẳng $%s$, suy ra chúng trùng nhau.' % (pA, pB, pC, d, pA, pB, pB, pC, d)),
        ('Hai đường thẳng $%s%s$ và $%s%s$ chỉ có đúng $1$ điểm chung là điểm $%s$' % (pA, pB, pB, pC, pB),
         'Sai. Vì $%s, %s, %s$ thẳng hàng nên $%s%s$ và $%s%s$ trùng nhau, chúng có vô số điểm chung.' % (pA, pB, pC, pA, pB, pB, pC)),
    )
    p2 = (
        ('\\True Điểm $%s$ không thuộc đường thẳng $%s%s$' % (pD, pA, pC),
         'Đúng. Đường thẳng $%s%s$ chính là đường thẳng $%s$, mà $%s \\notin %s$ nên $%s$ không thuộc đường thẳng $%s%s$.' % (pA, pC, d, pD, d, pD, pA, pC)),
        ('Điểm $%s$ nằm trên đường thẳng $%s%s$' % (pD, pA, pC),
         'Sai. Đường thẳng $%s%s$ trùng với đường thẳng $%s$, còn theo giả thiết $%s \\notin %s$.' % (pA, pC, d, pD, d)),
    )
    p3 = (
        ('\\True Hai đường thẳng $%s%s$ và $%s%s$ cắt nhau tại giao điểm $%s$' % (pA, pD, pB, pD, pD),
         'Đúng. Vì $%s, %s, %s$ không thẳng hàng nên hai đường thẳng $%s%s$ và $%s%s$ phân biệt và có điểm chung duy nhất là $%s$.' % (pA, pB, pD, pA, pD, pB, pD, pD)),
        ('Hai đường thẳng $%s%s$ và $%s%s$ song song với nhau' % (pA, pD, pB, pD),
         'Sai. Hai đường thẳng $%s%s$ và $%s%s$ có điểm chung là $%s$ nên chúng cắt nhau tại $%s$, không thể song song.' % (pA, pD, pB, pD, pD, pD)),
    )
    p4 = (
        ('\\True Vẽ được tất cả $4$ đường thẳng phân biệt đi qua các cặp điểm trong bốn điểm $%s, %s, %s, %s$' % (pA, pB, pC, pD),
         'Đúng. Ta có $1$ đường thẳng $%s$ (đi qua $%s, %s, %s$) và $3$ đường thẳng $%s%s, %s%s, %s%s$, tổng cộng có $4$ đường thẳng phân biệt.' % (d, pA, pB, pC, pD, pA, pD, pB, pD, pC)),
        ('Vẽ được tất cả $6$ đường thẳng phân biệt đi qua các cặp điểm trong bốn điểm $%s, %s, %s, %s$' % (pA, pB, pC, pD),
         'Sai. Vì ba điểm $%s, %s, %s$ thẳng hàng nên chỉ tạo ra $1$ đường thẳng chung, do đó chỉ có $1 + 3 = 4$ đường thẳng phân biệt.' % (pA, pB, pC)),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])

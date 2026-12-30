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

def bt_dang10_p2_b2_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'H', 'K', 'M', 'N'], 4)
    pA, pB, pC, pD = pts
    pO = 'O'
    pair = random.choice([('x', 'y'), ('u', 'v'), ('m', 'n')])
    lx, ly = pair
    noidungcauhoi = ('Cho hai tia đối nhau $%s%s$ và $%s%s$. Trên tia $%s%s$ lấy hai điểm $%s, %s$ sao cho điểm $%s$ nằm giữa $%s$ và $%s$. Trên tia $%s%s$ lấy hai điểm $%s, %s$ sao cho điểm $%s$ nằm giữa $%s$ và $%s$.' % (pO, lx, pO, ly, pO, lx, pA, pB, pA, pO, pB, pO, ly, pC, pD, pC, pO, pD))
    pair1 = (
        ('\\True Điểm $%s$ nằm giữa hai điểm $%s$ và $%s$; đồng thời hai điểm $%s$ và $%s$ nằm cùng phía đối với điểm $%s$' % (pO, pC, pA, pA, pB, pD),
         'Đúng. Thứ tự các điểm dọc theo đường thẳng $%s%s$ là $%s - %s - %s - %s - %s$ (hoặc ngược lại). Do đó $%s$ nằm giữa $%s$ và $%s$; cả $%s$ và $%s$ cùng phía đối với $%s$.' % (lx, ly, pD, pC, pO, pA, pB, pO, pC, pA, pA, pB, pD)),
        ('Điểm $%s$ nằm giữa hai điểm $%s$ và $%s$' % (pD, pC, pB),
         'Sai. Theo thứ tự $%s - %s - %s - %s - %s$, điểm $%s$ nằm giữa $%s$ và $%s$, còn $%s$ nằm về một phía ngoài cùng.' % (pD, pC, pO, pA, pB, pC, pD, pB, pD)),
    )
    pair2 = (
        ('\\True Hai tia $%s%s$ và $%s%s$ là hai tia trùng nhau' % (pC, pA, pC, pB),
         'Đúng. Theo thứ tự $%s - %s - %s - %s - %s$, cả $%s, %s, %s$ nằm về cùng một phía đối với $%s$, nên tia $%s%s$ và tia $%s%s$ trùng nhau.' % (pD, pC, pO, pA, pB, pO, pA, pB, pC, pC, pA, pC, pB)),
        ('Hai tia $%s%s$ và $%s%s$ là hai tia đối nhau' % (pO, lx, pC, pD),
         'Sai. Tia $%s%s$ có gốc $%s$ còn tia $%s%s$ có gốc $%s$ ($%s \\ne %s$), khác gốc nên không phải hai tia đối nhau.' % (pO, lx, pO, pC, pD, pC, pO, pC)),
    )
    pair3 = (
        ('\\True Điểm $%s$ thuộc tia $%s%s$ và không thuộc tia $%s%s$' % (pC, pA, pO, pA, pB),
         'Đúng. Vì $%s - %s - %s - %s - %s$ nên tia $%s%s$ đi qua $%s, %s, %s$, còn tia $%s%s$ là tia đối của tia $%s%s$ nên không chứa $%s$.' % (pD, pC, pO, pA, pB, pA, pO, pO, pC, pD, pA, pB, pA, pO, pC)),
        ('Điểm $%s$ thuộc tia $%s%s$' % (pD, pA, pB),
         'Sai. Tia $%s%s$ có gốc $%s$ hướng về phía $%s$, còn điểm $%s$ nằm về phía ngược lại ($%s$) nên $%s$ không thuộc tia $%s%s$.' % (pA, pB, pA, lx, pD, ly, pD, pA, pB)),
    )
    pair4 = (
        ('\\True Hai tia $%s%s$ và $%s%s$ là hai tia đối nhau' % (pC, pD, pC, pO),
         'Đúng. Điểm $%s$ nằm giữa hai điểm $%s$ và $%s$, nên hai tia $%s%s$ và $%s%s$ chung gốc $%s$ và hướng ngược chiều nhau trên đường thẳng $%s%s$, tức là đối nhau.' % (pC, pD, pO, pC, pD, pC, pO, pC, lx, ly)),
        ('Tổng số điểm nằm giữa hai điểm $%s$ và $%s$ trong các điểm đã nêu là $2$ điểm' % (pD, pB),
         'Sai. Giữa $%s$ và $%s$ có đúng $3$ điểm đã nêu là $%s, %s, %s$.' % (pD, pB, pC, pO, pA)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])

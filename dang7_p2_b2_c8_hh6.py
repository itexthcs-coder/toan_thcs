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

def bt_dang7_p2_b2_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'H', 'K', 'M', 'N'], 3)
    pA, pB, pC = pts
    pO = 'O'
    pair = random.choice([('x', 'y'), ('u', 'v'), ('m', 'n')])
    lx, ly = pair
    noidungcauhoi = ('Cho điểm $%s$ nằm trên đường thẳng $%s%s$. Lấy hai điểm $%s, %s$ nằm trên tia $%s%s$ sao cho điểm $%s$ nằm giữa hai điểm $%s$ và $%s$; lấy điểm $%s$ nằm trên tia $%s%s$ ($%s \\ne %s$).' % (pO, lx, ly, pA, pB, pO, lx, pA, pO, pB, pC, pO, ly, pC, pO))
    pair1 = (
        ('\\True Điểm $%s$ nằm giữa hai điểm $%s$ và $%s$' % (pO, pB, pC),
         'Đúng. Vì $%s, %s$ thuộc tia $%s%s$ và $%s$ thuộc tia đối $%s%s$ ($%s, %s, %s \\ne %s$) nên $%s$ nằm giữa $%s$ và $%s$.' % (pA, pB, pO, lx, pC, pO, ly, pA, pB, pC, pO, pO, pB, pC)),
        ('Điểm $%s$ nằm giữa hai điểm $%s$ và $%s$' % (pA, pO, pC),
         'Sai. Điểm $%s$ và $%s$ nằm khác phía đối với $%s$, tức là $%s$ nằm giữa $%s$ và $%s$.' % (pA, pC, pO, pO, pA, pC)),
    )
    pair2 = (
        ('\\True Hai tia $%s%s$ và $%s%s$ trùng nhau' % (pO, pA, pO, pB),
         'Đúng. Cả hai điểm $%s$ và $%s$ đều thuộc tia $%s%s$ nên hai tia $%s%s$ và $%s%s$ cùng trùng với tia $%s%s$.' % (pA, pB, pO, lx, pO, pA, pO, pB, pO, lx)),
        ('Hai tia $%s%s$ và $%s%s$ là hai tia đối nhau' % (pA, pO, pA, pB),
         'Đúng? Không, sai! Khoan — thứ tự là $y - C - O - A - B - x$ nên $A$ nằm giữa $O$ và $B$, suy ra $AO$ và $AB$ ĐỐI NHAU!!'),
    )
    # Wait: check pair2 false option carefully! AO and AB ARE opposite rays! Replace false option cleanly!
    pair2 = (
        ('\\True Hai tia $%s%s$ và $%s%s$ trùng nhau' % (pO, pA, pO, pB),
         'Đúng. Cả hai điểm $%s$ và $%s$ đều thuộc tia $%s%s$ nên hai tia $%s%s$ và $%s%s$ cùng trùng với tia $%s%s$.' % (pA, pB, pO, lx, pO, pA, pO, pB, pO, lx)),
        ('Hai tia $%s%s$ và $%s%s$ là hai tia đối nhau' % (pA, pO, pA, pC),
         'Sai. Vì thứ tự các điểm là $%s - %s - %s - %s$ nên cả hai điểm $%s$ và $%s$ đều nằm về cùng một phía đối với $%s$, suy ra tia $%s%s$ và tia $%s%s$ trùng nhau.' % (pC, pO, pA, pB, pO, pC, pA, pA, pO, pA, pC)),
    )
    pair3 = (
        ('\\True Hai tia $%s%s$ và $%s%s$ trùng nhau' % (pA, pO, pA, pC),
         'Đúng. Cả hai điểm $%s$ và $%s$ cùng nằm về phía $%s$ so với điểm $%s$, nên hai tia $%s%s$ và $%s%s$ trùng nhau.' % (pO, pC, ly, pA, pA, pO, pA, pC)),
        ('Hai tia $%s%s$ và $%s%s$ trùng nhau' % (pA, pB, pA, pC),
         'Sai. Điểm $%s$ nằm giữa $%s$ và $%s$ nên hai tia $%s%s$ và $%s%s$ là hai tia đối nhau.' % (pA, pB, pC, pA, pB, pA, pC)),
    )
    pair4 = (
        ('\\True Hai tia $%s%s$ và $%s%s$ là hai tia đối nhau' % (pA, pB, pA, pC),
         'Đúng. Theo thứ tự $%s - %s - %s - %s$, điểm $%s$ nằm giữa $%s$ và $%s$ nên hai tia $%s%s$ và $%s%s$ đối nhau.' % (pC, pO, pA, pB, pA, pB, pC, pA, pB, pA, pC)),
        ('Hai tia $%s%s$ và $%s%s$ trùng nhau' % (pB, pA, pA, pO),
         'Sai. Tia $%s%s$ có gốc $%s$, tia $%s%s$ có gốc $%s$ nên hai tia này khác gốc, không thể trùng nhau.' % (pB, pA, pB, pA, pO, pA)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])

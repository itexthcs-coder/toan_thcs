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

def bt_dang13_p2_b2_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'H', 'K', 'M', 'N'], 3)
    pA, pB, pC = pts
    pO = 'O'
    pair = random.choice([('x', 'y'), ('u', 'v'), ('m', 'n')])
    lx, ly = pair
    noidungcauhoi = ('Cho điểm $%s$ thuộc đường thẳng $%s%s$. Lấy ba điểm phân biệt $%s, %s, %s$ đều khác $%s$ sao cho: $%s$ thuộc tia $%s%s$; $%s$ thuộc tia $%s%s$; $%s$ thuộc tia $%s%s$ và điểm $%s$ nằm giữa hai điểm $%s$ và $%s$.' % (pO, lx, ly, pA, pB, pC, pO, pA, pO, lx, pB, pO, ly, pC, pO, lx, pA, pO, pC))
    pair1 = (
        ('\\True Điểm $%s$ nằm giữa hai điểm $%s$ và $%s$; điểm $%s$ cũng nằm giữa hai điểm $%s$ và $%s$' % (pO, pB, pA, pO, pB, pC),
         'Đúng. Thứ tự bốn điểm dọc theo đường thẳng là $%s - %s - %s - %s$, nên $%s$ nằm giữa $%s$ và $%s$, đồng thời nằm giữa $%s$ và $%s$.' % (pB, pO, pA, pC, pO, pB, pA, pB, pC)),
        ('Điểm $%s$ nằm giữa hai điểm $%s$ và $%s$' % (pC, pO, pA),
         'Sai. Theo giả thiết điểm $%s$ nằm giữa hai điểm $%s$ và $%s$ (thứ tự là $%s - %s - %s - %s$).' % (pA, pO, pC, pB, pO, pA, pC)),
    )
    pair2 = (
        ('\\True Hai tia $%s%s$ và $%s%s$ trùng nhau; hai tia $%s%s$ và $%s%s$ trùng nhau' % (pA, pB, pA, pO, pA, pC, pA, lx),
         'Đúng. Theo thứ tự $%s - %s - %s - %s$, hai điểm $%s, %s$ nằm cùng phía đối với $%s$ nên $%s%s$ trùng $%s%s$; $%s$ nằm về phía $%s$ của $%s$ nên $%s%s$ trùng $%s%s$.' % (pB, pO, pA, pC, pB, pO, pA, pA, pB, pA, pO, pC, lx, pA, pA, pC, pA, lx)),
        ('Hai tia $%s%s$ và $%s%s$ trùng nhau' % (pA, pO, pA, pC),
         'Sai. Điểm $%s$ nằm giữa hai điểm $%s$ và $%s$, nên hai tia $%s%s$ và $%s%s$ đối nhau chứ không trùng nhau.' % (pA, pO, pC, pA, pO, pA, pC)),
    )
    pair3 = (
        ('\\True Hai tia $%s%s$ và $%s%s$ là hai tia đối nhau' % (pA, pB, pA, pC),
         'Đúng. Vì điểm $%s$ nằm giữa $%s$ và $%s$ nên hai tia $%s%s$ và $%s%s$ là hai tia đối nhau.' % (pA, pB, pC, pA, pB, pA, pC)),
        ('Hai tia $%s%s$ và $%s%s$ không có điểm chung nào' % (pO, pC, pB, pA),
         'Sai. Tia $%s%s$ chứa đoạn $%s%s$, còn tia $%s%s$ chứa cả $%s, %s, %s$, nên chúng có vô số điểm chung (từ $%s$ đến $%s$ trở đi về phía $%s$).' % (pO, pC, pO, pC, pB, pA, pO, pA, pC, pO, pC, lx)),
    )
    pair4 = (
        ('\\True Trong bốn điểm $%s, %s, %s, %s$, tổng số tia phân biệt trên đường thẳng $%s%s$ có gốc tại một trong bốn điểm đó là $8$ tia' % (pO, pA, pB, pC, lx, ly),
         'Đúng. Có $4$ điểm phân biệt trên đường thẳng $%s%s$, mỗi điểm là gốc của $2$ tia đối nhau nên có tất cả $4 \\cdot 2 = 8$ tia phân biệt.' % (lx, ly)),
        ('Hai tia $%s%s$ và $%s%s$ là hai tia đối nhau' % (pO, pB, pC, lx),
         'Sai. Hai tia $%s%s$ và $%s%s$ khác gốc ($%s \\ne %s$) nên không phải hai tia đối nhau.' % (pO, pB, pC, lx, pO, pC)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])

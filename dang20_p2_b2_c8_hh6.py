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

def bt_dang20_p2_b2_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'M', 'N', 'P'], 3)
    pA, pB, pC = pts
    pO = 'O'
    a = random.choice([12, 15, 18, 20])
    b = a + random.choice([10, 12, 15, 20])
    c = random.choice([14, 16, 22, 25])
    noidungcauhoi = ('Trên một đoạn đường thẳng, người ta lấy cột mốc $%s$ làm gốc dựng hai tia đối nhau $%s x$ (hướng về phía Bắc) và $%s y$ (hướng về phía Nam). Trên tia $%s x$ cắm hai cọc tiêu $%s$ và $%s$ sao cho $%s$ cách $%s$ là $%d\\text{ m}$ và $%s$ cách $%s$ là $%d\\text{ m}$; trên tia $%s y$ cắm cọc tiêu $%s$ cách $%s$ là $%d\\text{ m}$.' % (pO, pO, pO, pO, pA, pB, pA, pO, a, pB, pO, b, pO, pC, pO, c))
    pair1 = (
        ('\\True Hai tia $%s%s$ và $%s%s$ là hai tia trùng nhau và cọc $%s$ nằm giữa mốc $%s$ và cọc $%s$' % (pO, pA, pO, pB, pA, pO, pB),
         'Đúng. Vì $%s, %s$ cùng thuộc tia $%s x$ và $%d < %d$ (cọc $%s$ gần mốc $%s$ hơn cọc $%s$) nên $%s$ nằm giữa $%s$ và $%s$; tia $%s%s$ và tia $%s%s$ cùng trùng với tia $%s x$.' % (pA, pB, pO, a, b, pA, pO, pB, pA, pO, pB, pO, pA, pO, pB, pO)),
        ('Cọc $%s$ nằm giữa mốc $%s$ và cọc $%s$' % (pB, pO, pA),
         'Sai. Trên tia $%s x$, khoảng cách $%d\\text{ m} < %d\\text{ m}$ nên cọc $%s$ nằm gần mốc $%s$ hơn cọc $%s$, tức là $%s$ nằm giữa $%s$ và $%s$.' % (pO, a, b, pA, pO, pB, pA, pO, pB)),
    )
    pair2 = (
        ('\\True Hai cọc $%s$ và $%s$ nằm khác phía đối với mốc $%s$' % (pA, pC, pO),
         'Đúng. Cọc $%s$ nằm trên tia $%s x$ (phía Bắc) và cọc $%s$ nằm trên tia đối $%s y$ (phía Nam), nên chúng nằm khác phía đối với mốc $%s$.' % (pA, pO, pC, pO, pO)),
        ('Hai cọc $%s$ và $%s$ nằm cùng phía đối với mốc $%s$' % (pB, pC, pO),
         'Sai. Cọc $%s$ nằm về phía Bắc của $%s$, còn cọc $%s$ nằm về phía Nam của $%s$, nên chúng nằm khác phía đối với $%s$.' % (pB, pO, pC, pO, pO)),
    )
    pair3 = (
        ('\\True Cọc $%s$ thuộc tia $%s%s$ và mốc $%s$ cũng thuộc tia $%s%s$' % (pC, pB, pA, pO, pB, pA),
         'Đúng. Tia $%s%s$ đi từ $%s$ qua $%s$ (về phía Nam), kéo dài qua mốc $%s$ và đi vào tia $%s y$ nên đi qua cả $%s$ và $%s$.' % (pB, pA, pB, pA, pO, pO, pO, pC)),
        ('Cọc $%s$ thuộc tia $%s%s$' % (pC, pA, pB),
         'Sai. Tia $%s%s$ hướng về phía Bắc (phía $x$), còn cọc $%s$ ở phía Nam của mốc $%s$, nên $%s$ không thuộc tia $%s%s$.' % (pA, pB, pC, pO, pC, pA, pB)),
    )
    pair4 = (
        ('\\True Hai tia $%s%s$ và $%s%s$ là hai tia đối nhau' % (pA, pO, pA, pB),
         'Đúng. Thứ tự trên con đường thẳng từ Nam ra Bắc là $%s - %s - %s - %s$, điểm $%s$ nằm giữa $%s$ và $%s$ nên hai tia $%s%s$ và $%s%s$ là hai tia đối nhau.' % (pC, pO, pA, pB, pA, pO, pB, pA, pO, pA, pB)),
        ('Hai tia $%s%s$ và $%s%s$ trùng nhau' % (pA, pO, pA, pB),
         'Sai. Vì $%s$ nằm giữa $%s$ và $%s$ nên hai tia $%s%s$ và $%s%s$ là hai tia đối nhau.' % (pA, pO, pB, pA, pO, pA, pB)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])

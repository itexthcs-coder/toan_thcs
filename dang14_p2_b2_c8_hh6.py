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

def bt_dang14_p2_b2_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'H', 'K', 'M', 'N'], 5)
    pA, pB, pC, pD, pE = pts
    noidungcauhoi = ('Cho năm điểm phân biệt $%s, %s, %s, %s, %s$ cùng nằm trên một đường thẳng, thỏa mãn các điều kiện: điểm $%s$ nằm giữa $%s$ và $%s$; điểm $%s$ nằm giữa $%s$ và $%s$; đồng thời điểm $%s$ nằm trên tia $%s%s$ sao cho $%s$ nằm giữa $%s$ và $%s$.' % (pA, pB, pC, pD, pE, pC, pA, pE, pB, pA, pC, pD, pC, pE, pE, pC, pD))
    pair1 = (
        ('\\True Thứ tự năm điểm dọc theo đường thẳng là $%s - %s - %s - %s - %s$' % (pA, pB, pC, pE, pD),
         'Đúng. Vì $%s$ giữa $%s, %s$; $%s$ giữa $%s, %s$; và $%s$ giữa $%s, %s$, nên thứ tự lần lượt là $%s - %s - %s - %s - %s$.' % (pC, pA, pE, pB, pA, pC, pE, pC, pD, pA, pB, pC, pE, pD)),
        ('Điểm $%s$ nằm giữa hai điểm $%s$ và $%s$' % (pE, pC, pA),
         'Sai. Theo giả thiết điểm $%s$ nằm giữa $%s$ và $%s$ (thứ tự là $%s - %s - %s - %s - %s$).' % (pC, pA, pE, pA, pB, pC, pE, pD)),
    )
    pair2 = (
        ('\\True Hai tia $%s%s$ và $%s%s$ là hai tia đối nhau' % (pC, pB, pC, pE),
         'Đúng. Điểm $%s$ nằm giữa $%s$ và $%s$ nên hai tia $%s%s$ và $%s%s$ là hai tia đối nhau.' % (pC, pB, pE, pC, pB, pC, pE)),
        ('Hai tia $%s%s$ và $%s%s$ là hai tia đối nhau' % (pC, pA, pC, pB),
         'Sai. Theo thứ tự $%s - %s - %s - %s - %s$, hai điểm $%s$ và $%s$ nằm cùng phía đối với $%s$, nên hai tia $%s%s$ và $%s%s$ trùng nhau.' % (pA, pB, pC, pE, pD, pA, pB, pC, pC, pA, pC, pB)),
    )
    pair3 = (
        ('\\True Hai tia $%s%s$ và $%s%s$ là hai tia đối nhau; hai tia $%s%s$ và $%s%s$ trùng nhau' % (pB, pA, pB, pC, pB, pE, pB, pD),
         'Đúng. Vì $%s$ nằm giữa $%s, %s$ nên $%s%s$ và $%s%s$ đối nhau; vì $%s, %s$ cùng phía đối với $%s$ nên $%s%s$ và $%s%s$ trùng nhau.' % (pB, pA, pC, pB, pA, pB, pC, pE, pD, pB, pB, pE, pB, pD)),
        ('Có đúng $2$ điểm trong năm điểm đã cho nằm giữa hai điểm $%s$ và $%s$' % (pA, pD),
         'Sai. Theo thứ tự $%s - %s - %s - %s - %s$, có $3$ điểm nằm giữa $%s$ và $%s$ là $%s, %s, %s$.' % (pA, pB, pC, pE, pD, pA, pD, pB, pC, pE)),
    )
    pair4 = (
        ('\\True Điểm $%s$ nằm giữa $%s$ và $%s$, đồng thời hai điểm $%s$ và $%s$ nằm cùng phía đối với điểm $%s$' % (pC, pB, pD, pA, pC, pE),
         'Đúng. Từ thứ tự $%s - %s - %s - %s - %s$, điểm $%s$ nằm giữa $%s$ và $%s$; cả $%s$ và $%s$ nằm về cùng một phía đối với $%s$.' % (pA, pB, pC, pE, pD, pC, pB, pD, pA, pC, pE)),
        ('Hai tia $%s%s$ và $%s%s$ trùng nhau' % (pE, pC, pE, pD),
         'Sai. Điểm $%s$ nằm giữa $%s$ và $%s$ nên hai tia $%s%s$ và $%s%s$ là hai tia đối nhau.' % (pE, pC, pD, pE, pC, pE, pD)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])

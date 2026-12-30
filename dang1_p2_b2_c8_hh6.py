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

def bt_dang1_p2_b2_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'D', 'E', 'H', 'K', 'M', 'N', 'P'], 4)
    pA, pB, pC, pD = pts
    noidungcauhoi = ('Cho bốn điểm phân biệt $%s, %s, %s, %s$ cùng nằm trên một đường thẳng, biết rằng: điểm $%s$ nằm giữa hai điểm $%s$ và $%s$; hai điểm $%s$ và $%s$ nằm cùng phía đối với điểm $%s$; đồng thời điểm $%s$ nằm giữa hai điểm $%s$ và $%s$.' % (pA, pB, pC, pD, pB, pA, pC, pA, pD, pB, pD, pA, pB))
    pair1 = (
        ('\\True Thứ tự bốn điểm đó dọc theo đường thẳng có thể viết là $%s - %s - %s - %s$' % (pA, pD, pB, pC),
         'Đúng. Vì $%s$ nằm giữa $%s$ và $%s$, lại có $%s$ nằm giữa $%s$ và $%s$ nên thứ tự bốn điểm dọc theo đường thẳng là $%s - %s - %s - %s$.' % (pB, pA, pC, pD, pA, pB, pA, pD, pB, pC)),
        ('Điểm $%s$ nằm giữa hai điểm $%s$ và $%s$' % (pB, pA, pD),
         'Sai. Theo giả thiết điểm $%s$ nằm giữa hai điểm $%s$ và $%s$ nên thứ tự là $%s - %s - %s - %s$.' % (pD, pA, pB, pA, pD, pB, pC)),
    )
    pair2 = (
        ('\\True Hai điểm $%s$ và $%s$ nằm khác phía đối với điểm $%s$' % (pA, pC, pD),
         'Đúng. Theo thứ tự $%s - %s - %s - %s$, điểm $%s$ nằm giữa $%s$ và $%s$ nên hai điểm $%s$ và $%s$ nằm khác phía đối với $%s$.' % (pA, pD, pB, pC, pD, pA, pC, pA, pC, pD)),
        ('Hai điểm $%s$ và $%s$ nằm cùng phía đối với điểm $%s$' % (pA, pC, pD),
         'Sai. Điểm $%s$ nằm giữa $%s$ và $%s$ nên $%s$ và $%s$ nằm khác phía đối với $%s$.' % (pD, pA, pC, pA, pC, pD)),
    )
    pair3 = (
        ('\\True Ba điểm $%s, %s, %s$ cùng nằm một phía đối với điểm $%s$' % (pD, pB, pC, pA),
         'Đúng. Từ thứ tự $%s - %s - %s - %s$, cả ba điểm $%s, %s, %s$ nằm về cùng một phía đối với điểm $%s$.' % (pA, pD, pB, pC, pD, pB, pC, pA)),
        ('Điểm $%s$ nằm giữa hai điểm $%s$ và $%s$' % (pD, pB, pC),
         'Sai. Từ thứ tự $%s - %s - %s - %s$, điểm nằm giữa $%s$ và $%s$ không phải là $%s$, mà $%s$ nằm giữa $%s$ và $%s$.' % (pA, pD, pB, pC, pB, pC, pD, pB, pD, pC)),
    )
    pair4 = (
        ('\\True Điểm $%s$ nằm giữa hai điểm $%s$ và $%s$' % (pB, pD, pC),
         'Đúng. Từ thứ tự $%s - %s - %s - %s$, điểm $%s$ nằm giữa hai điểm $%s$ và $%s$.' % (pA, pD, pB, pC, pB, pD, pC)),
        ('Hai điểm $%s$ và $%s$ nằm khác phía đối với điểm $%s$' % (pB, pC, pD),
         'Sai. Theo thứ tự $%s - %s - %s - %s$, cả hai điểm $%s$ và $%s$ đều nằm cùng một phía đối với $%s$.' % (pA, pD, pB, pC, pB, pC, pD)),
    )
    return _build_tfn_content(noidungcauhoi, [pair1, pair2, pair3, pair4])

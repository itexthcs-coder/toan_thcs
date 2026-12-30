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

def bt_dang16_p1_b2_c8_hh6(self):
    n = random.choice([2, 3, 4, 5, 6])
    ans = 2 * n
    pair = random.choice([('x', 'y'), ('a', 'b'), ('m', 'n')])
    lx, ly = pair
    candidates = [n, int(sp.binomial(n, 2)) if n >= 2 else 1, 2 * n - 1, 2 * n + 2, n + 2]
    distractors = []
    for c in candidates:
        if c > 0 and c != ans and c not in distractors:
            distractors.append(c)
        if len(distractors) == 3:
            break
    noidungcauhoi = ('Trên đường thẳng $%s%s$ lấy $%d$ điểm phân biệt. Hỏi trên hình có tất cả bao nhiêu tia phân biệt có gốc là một trong $%d$ điểm đã cho?' % (lx, ly, n, n))
    da = '$%d$ tia' % ans
    ds = ['$%d$ tia' % d for d in distractors]
    loigiai = ('Mỗi điểm trong $%d$ điểm trên đường thẳng $%s%s$ là gốc chung của đúng $2$ tia đối nhau hướng về hai phía $%s$ và $%s$.\\\\\nCác tia có gốc khác nhau thì luôn phân biệt nhau. Vậy có tất cả $2 \\cdot %d = %d$ tia phân biệt.' % (n, lx, ly, lx, ly, n, ans))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)

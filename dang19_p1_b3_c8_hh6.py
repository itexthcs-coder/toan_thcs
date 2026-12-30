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


def _fmt_dec(val):
    s = format(val.normalize(), 'f')
    if '.' in s:
        s = s.rstrip('0').rstrip('.')
    return s.replace('.', ',')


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
def bt_dang19_p1_b3_c8_hh6(self):
    pts = random.sample(['A', 'B', 'M', 'N', 'P', 'Q'], 2)
    pA, pB = pts
    oa_10 = random.choice([25, 35, 42, 45, 55])
    ob_10 = random.choice([15, 25, 38, 45, 65])
    ab_10 = oa_10 + ob_10
    oa_dec = Decimal(str(oa_10)) / Decimal('10')
    ob_dec = Decimal(str(ob_10)) / Decimal('10')
    ab_dec = Decimal(str(ab_10)) / Decimal('10')
    diff_dec = abs(oa_dec - ob_dec)
    noidungcauhoi = ('Trên đường thẳng $xy$ lấy điểm $O$. Lấy điểm $%s$ thuộc tia $Ox$ sao cho $O%s = %s\\text{ cm}$ và điểm $%s$ thuộc tia $Oy$ sao cho $O%s = %s\\text{ cm}$. Độ dài đoạn thẳng $%s%s$ bằng bao nhiêu?' % (pA, pA, _fmt_dec(oa_dec), pB, pB, _fmt_dec(ob_dec), pA, pB))
    da = '$%s\\text{ cm}$' % _fmt_dec(ab_dec)
    ds = [
        '$%s\\text{ cm}$' % (_fmt_dec(diff_dec) if diff_dec > 0 else _fmt_dec(oa_dec)),
        '$%s\\text{ cm}$' % _fmt_dec(ab_dec + Decimal('1')),
        '$%s\\text{ cm}$' % _fmt_dec(ab_dec - Decimal('0.5')),
    ]
    loigiai = ('Vì $%s$ thuộc tia $Ox$ ($%s \\ne O$) và $%s$ thuộc tia đối $Oy$ ($%s \\ne O$) nên điểm $O$ nằm giữa hai điểm $%s$ và $%s$.\\\\\nDo đó: $%s%s = O%s + O%s = %s + %s = %s\\text{ (cm)}$.' % (pA, pA, pB, pB, pA, pB, pA, pB, pA, pB, _fmt_dec(oa_dec), _fmt_dec(ob_dec), _fmt_dec(ab_dec)))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)

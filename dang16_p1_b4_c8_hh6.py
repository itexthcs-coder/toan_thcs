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
def bt_dang16_p1_b4_c8_hh6(self):
    pts = random.sample(['A', 'B', 'M', 'P', 'Q', 'I'], 3)
    pA, pB, pM = pts
    oa = random.choice([3, 4, 5])
    ab = random.choice([3, 4, 5, 6])
    ob = oa + ab
    am_d = Decimal(str(ab)) / Decimal('2')
    om_d = Decimal(str(oa)) + am_d
    noidungcauhoi = ('Trên tia $Ox$, lấy hai điểm phân biệt $%s$ và $%s$ sao cho $O%s = %d\\text{ cm}$ và $O%s = %d\\text{ cm}$. Gọi $%s$ là trung điểm của đoạn thẳng $%s%s$. Độ dài đoạn thẳng $O%s$ bằng bao nhiêu?' % (pA, pB, pA, oa, pB, ob, pM, pA, pB, pM))
    da = '$%s\\text{ cm}$' % _fmt_dec(om_d)
    ds = [
        '$%s\\text{ cm}$' % _fmt_dec(am_d),
        '$%s\\text{ cm}$' % _fmt_dec(om_d + Decimal('1')),
        '$%s\\text{ cm}$' % _fmt_dec(om_d - Decimal('1')),
    ]
    loigiai = ('Trên tia $Ox$, vì $O%s < O%s$ ($%d < %d$) nên $%s$ nằm giữa $O$ và $%s$, suy ra $%s%s = %d - %d = %d\\text{ cm}$.\\\\\nVì $%s$ là trung điểm của $%s%s$ nên $%s%s = \\dfrac{%d}{2} = %s\\text{ cm}$.\\\\\nVì $%s$ nằm giữa $O$ và $%s$ nên $O%s = O%s + %s%s = %d + %s = %s\\text{ (cm)}$.' % (pA, pB, oa, ob, pA, pB, pA, pB, ob, oa, ab, pM, pA, pB, pA, pM, ab, _fmt_dec(am_d), pA, pM, pM, pA, pA, pM, oa, _fmt_dec(am_d), _fmt_dec(om_d)))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)

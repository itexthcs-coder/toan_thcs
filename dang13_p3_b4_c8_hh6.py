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


def _p3_wrap(noidungcauhoi, kq_str, loigiai):
    assert 1 <= len(kq_str) <= 4, 'Answer exceeds 4 chars: ' + str(kq_str)
    dapan = '\\shortans[0]{$%s$}\n' % kq_str
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')


def bt_dang13_p3_b4_c8_hh6(self):
    pts = random.sample(['A', 'B', 'I', 'K', 'H'], 5)
    pA, pH, pI, pK, pB = pts
    half_len = random.choice([4, 6, 8, 10, 12])
    ab = 2 * half_len
    ik = random.choice([1, 2, 3])
    while ik >= half_len:
        ik -= 1
    ak = half_len + ik
    ah = Decimal(str(ak)) / Decimal('2')
    hi = Decimal(str(half_len)) - ah
    kq_str = _fmt_dec(hi)
    noidungcauhoi = ('Cho đoạn thẳng $%s%s = %d\\text{ cm}$ có trung điểm $%s$. Trên đoạn thẳng $%s%s$ lấy điểm $%s$ sao cho $%s%s = %d\\text{ cm}$. Gọi $%s$ là trung điểm của đoạn thẳng $%s%s$. Tính độ dài đoạn thẳng $%s%s$ (đơn vị: $\\text{cm}$).' % (pA, pB, ab, pI, pI, pB, pK, pI, pK, ik, pH, pA, pK, pH, pI))
    loigiai = ('Vì $%s$ là trung điểm của $%s%s$ nên $%s%s = %s%s = \\dfrac{%d}{2} = %d\\text{ (cm)}$.\\\nVì $%s$ nằm giữa $%s$ và $%s$ nên $%s$ nằm giữa $%s$ và $%s$, suy ra $%s%s = %s%s + %s%s = %d + %d = %d\\text{ (cm)}$.\\\nVì $%s$ là trung điểm của $%s%s$ nên $%s%s = \\dfrac{%d}{2} = %s\\text{ (cm)}$.\\\nTrên đoạn thẳng $%s%s$, vì $%s%s < %s%s$ ($%s < %d$) nên $%s$ nằm giữa $%s$ và $%s$.\\\nVậy $%s%s = %s%s - %s%s = %d - %s = %s\\text{ (cm)}$.' % (pI, pA, pB, pA, pI, pI, pB, ab, half_len, pK, pI, pB, pI, pA, pK, pA, pK, pA, pI, pI, pK, half_len, ik, ak, pH, pA, pK, pA, pH, ak, _fmt_dec(ah), pA, pK, pA, pH, pA, pI, _fmt_dec(ah), half_len, pH, pA, pI, pH, pI, pA, pI, pA, pH, half_len, _fmt_dec(ah), kq_str))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)

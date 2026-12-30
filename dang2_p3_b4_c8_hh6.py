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


def bt_dang2_p3_b4_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'M', 'N'], 5)
    pA, pM, pC, pN, pB = pts
    cb = random.choice([2, 3, 4, 5, 6])
    h = random.choice([2, 4, 6, 8])
    ac = cb + h
    ab = ac + cb
    mn = Decimal(str(ab)) / Decimal('2')
    s_mn = _fmt_dec(mn)
    ask_ac = random.choice([True, False])
    if ask_ac:
        kq_str = str(ac)
        target_seg = '%s%s' % (pA, pC)
        last_step = 'ta có $%s%s = \\dfrac{%d + %d}{2} = %d\\text{ (cm)}$.' % (pA, pC, ab, h, ac)
    else:
        kq_str = str(cb)
        target_seg = '%s%s' % (pC, pB)
        last_step = 'ta có $%s%s = \\dfrac{%d - %d}{2} = %d\\text{ (cm)}$.' % (pC, pB, ab, h, cb)
    noidungcauhoi = ('Cho điểm $%s$ nằm giữa hai điểm $%s$ và $%s$ sao cho $%s%s - %s%s = %d\\text{ cm}$. Gọi $%s$ và $%s$ lần lượt là trung điểm của các đoạn thẳng $%s%s$ và $%s%s$. Biết $%s%s = %s\\text{ cm}$, độ dài đoạn thẳng $%s$ bằng bao nhiêu xăng-ti-mét?' % (pC, pA, pB, pA, pC, pC, pB, h, pM, pN, pA, pC, pC, pB, pM, pN, s_mn, target_seg))
    loigiai = ('Vì $%s$ nằm giữa $%s, %s$ và $%s, %s$ lần lượt là trung điểm của $%s%s, %s%s$ nên $%s$ nằm giữa $%s$ và $%s$.\\\nDo đó $%s%s = %s%s + %s%s = \\dfrac{%s%s + %s%s}{2} = \\dfrac{%s%s}{2}$, suy ra $%s%s = 2 \\cdot %s%s = 2 \\cdot %s = %d\\text{ (cm)}$.\\\nVì $%s%s + %s%s = %d\\text{ cm}$ và $%s%s - %s%s = %d\\text{ cm}$ nên %s' % (pC, pA, pB, pM, pN, pA, pC, pC, pB, pC, pM, pN, pM, pN, pM, pC, pC, pN, pA, pC, pC, pB, pA, pB, pA, pB, pM, pN, s_mn, ab, pA, pC, pC, pB, ab, pA, pC, pC, pB, h, last_step))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)

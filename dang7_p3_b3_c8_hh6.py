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
def bt_dang7_p3_b3_c8_hh6(self):
    pts = random.sample(['A', 'B', 'C', 'M', 'N', 'P'], 3)
    pA, pB, pC = pts
    ab_10 = random.choice([35, 45, 55, 65, 72])
    bc_10 = random.choice([15, 22, 25, 32])
    m_max = Decimal(str(ab_10 + bc_10)) / Decimal('10')
    m_min = Decimal(str(ab_10 - bc_10)) / Decimal('10')
    ab_d = Decimal(str(ab_10)) / Decimal('10')
    kq_str = _fmt_dec(ab_d)
    noidungcauhoi = (
        'Cho ba điểm phân biệt $%s, %s, %s$ cùng nằm trên một đường thẳng sao cho $%s%s > %s%s$. '
        'Biết rằng tùy theo vị trí của điểm $%s$, độ dài đoạn thẳng $%s%s$ có thể nhận giá trị lớn nhất bằng $%s\\text{ cm}$ hoặc giá trị nhỏ nhất bằng $%s\\text{ cm}$. '
        'Tính độ dài đoạn thẳng $%s%s$ (đơn vị: $\\text{cm}$).'
    ) % (pA, pB, pC, pA, pB, pB, pC, pC, pA, pC, _fmt_dec(m_max), _fmt_dec(m_min), pA, pB)
    loigiai = (
        'Khi ba điểm $%s, %s, %s$ thẳng hàng với $%s%s > %s%s$:\\\\\n'
        '- Độ dài $%s%s$ lớn nhất khi điểm $%s$ nằm giữa $%s$ và $%s$: $%s%s + %s%s = %s\\text{ cm}$.\\\\\n'
        '- Độ dài $%s%s$ nhỏ nhất khi điểm $%s$ nằm giữa $%s$ và $%s$: $%s%s - %s%s = %s\\text{ cm}$.\\\\\n'
        'Vậy độ dài đoạn thẳng $%s%s$ là: $\\dfrac{%s + %s}{2} = %s\\text{ (cm)}$.'
    ) % (pA, pB, pC, pA, pB, pB, pC, pA, pC, pB, pA, pC, pA, pB, pB, pC, _fmt_dec(m_max), pA, pC, pC, pA, pB, pA, pB, pB, pC, _fmt_dec(m_min), pA, pB, _fmt_dec(m_max), _fmt_dec(m_min), kq_str)
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)

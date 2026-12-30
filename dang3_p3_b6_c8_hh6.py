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


def bt_dang3_p3_b6_c8_hh6(self):
    cases = [
        (1, 12, 90, 'góc vuông', Decimal('7.5')),
        (1, 20, 90, 'góc vuông', Decimal('4.5')),
        (1, 24, 180, 'góc bẹt', Decimal('7.5')),
        (1, 40, 180, 'góc bẹt', Decimal('4.5')),
        (2, 5, 180, 'góc bẹt', Decimal('72')),
        (5, 6, 180, 'góc bẹt', Decimal('150')),
        (7, 10, 90, 'góc vuông', Decimal('63')),
        (5, 12, 180, 'góc bẹt', Decimal('75')),
    ]
    p, q, base_deg, base_name, ans_dec = random.choice(cases)
    kq_str = _fmt_dec(ans_dec)
    v = random.choice(['O', 'A', 'M', 'B'])
    noidungcauhoi = ('Cho góc $\\widehat{%s}$ có số đo bằng $\\dfrac{%d}{%d}$ số đo của một %s. Hỏi góc $\\widehat{%s}$ có số đo bằng bao nhiêu độ? (Nếu là số thập phân thì dùng dấu phẩy).' % (v, p, q, base_name, v))
    loigiai = ('Vì %s có số đo bằng $%d^\\circ$, nên số đo góc $\\widehat{%s}$ là: $\\dfrac{%d}{%d} \\cdot %d^\\circ = %s^\\circ$.\\\\\nVậy đáp án là $%s$.' % (base_name, base_deg, v, p, q, base_deg, kq_str, kq_str))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)

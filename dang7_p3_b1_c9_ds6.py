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


def bt_dang7_p3_b1_c9_ds6(self):
    # Chuan: so do goc hop le (0 < x <= 180)
    n_bad = random.choice([2, 3, 4])
    bad_pool = [-15, 0, 185, 195, 210, 250, -30]
    good_pool = [15, 30, 45, 60, 75, 90, 110, 135, 150, 180]
    bads = random.sample(bad_pool, n_bad)
    goods = random.sample(good_pool, 10 - n_bad)
    all_v = bads + goods
    random.shuffle(all_v)
    seq_txt = '; '.join('$%d^\\circ$' % v for v in all_v)
    kq_str = str(n_bad)
    noidungcauhoi = ('Một dãy gồm $10$ số liệu ghi lại số đo của các góc khác nhau (một góc phải có số đo dương và không vượt quá $180^\\circ$):\\\\\n%s.\\\\\nCó tất cả bao nhiêu số liệu \\textbf{không hợp lí} trong dãy trên?' % seq_txt)
    loigiai = ('Số đo của một góc (lớn hơn góc không) phải thỏa mãn $0^\\circ < \\alpha \\le 180^\\circ$.\\\\\nCác số liệu không hợp lí trong dãy là: %s.\\\\\nVậy có tất cả $%d$ số liệu không hợp lí.' % (', '.join('$%d^\\circ$' % v for v in bads), n_bad))
    return _p3_wrap(noidungcauhoi, kq_str, loigiai)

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
def bt_dang14_p1_b3_c8_hh6(self):
    # Ensure strictly distinct lengths in mm
    choices_sets = [
        [('AB', 35, '3,5\\text{ cm}'), ('CD', 42, '42\\text{ mm}'), ('EF', 50, '0,5\\text{ dm}')],
        [('MN', 28, '28\\text{ mm}'), ('PQ', 40, '0,4\\text{ dm}'), ('HK', 36, '3,6\\text{ cm}')],
        [('AB', 65, '6,5\\text{ cm}'), ('CD', 58, '58\\text{ mm}'), ('EF', 70, '0,7\\text{ dm}')],
        [('MN', 45, '4,5\\text{ cm}'), ('PQ', 30, '0,3\\text{ dm}'), ('HK', 52, '52\\text{ mm}')],
    ]
    items = list(random.choice(choices_sets))
    random.shuffle(items)
    sorted_inc = sorted(items, key=lambda x: x[1])
    s1, s2, s3 = sorted_inc[0][0], sorted_inc[1][0], sorted_inc[2][0]
    order_dir = random.choice(['inc', 'dec'])
    desc_text = ', '.join(['$%s = %s$' % (it[0], it[2]) for it in items])
    conv_text = '; '.join(['$%s = %s = %d\\text{ mm}$' % (it[0], it[2], it[1]) for it in items])
    if order_dir == 'inc':
        noidungcauhoi = ('Cho ba đoạn thẳng có độ dài lần lượt là %s. Thứ tự sắp xếp các đoạn thẳng theo độ dài tăng dần là' % desc_text)
        da = '$%s, %s, %s$' % (s1, s2, s3)
        ds = ['$%s, %s, %s$' % (s3, s2, s1), '$%s, %s, %s$' % (s1, s3, s2), '$%s, %s, %s$' % (s2, s1, s3)]
        loigiai = ('Đổi các độ dài về cùng đơn vị $\\text{mm}$: %s.\\\\\nVì $%d < %d < %d$ nên thứ tự tăng dần là: $%s, %s, %s$.' % (conv_text, sorted_inc[0][1], sorted_inc[1][1], sorted_inc[2][1], s1, s2, s3))
    else:
        noidungcauhoi = ('Cho ba đoạn thẳng có độ dài lần lượt là %s. Thứ tự sắp xếp các đoạn thẳng theo độ dài giảm dần là' % desc_text)
        da = '$%s, %s, %s$' % (s3, s2, s1)
        ds = ['$%s, %s, %s$' % (s1, s2, s3), '$%s, %s, %s$' % (s3, s1, s2), '$%s, %s, %s$' % (s2, s3, s1)]
        loigiai = ('Đổi các độ dài về cùng đơn vị $\\text{mm}$: %s.\\\\\nVì $%d > %d > %d$ nên thứ tự giảm dần là: $%s, %s, %s$.' % (conv_text, sorted_inc[2][1], sorted_inc[1][1], sorted_inc[0][1], s3, s2, s1))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)

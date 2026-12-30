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


def bt_dang13_p1_b6_c8_hh6(self):
    v = random.choice(['A', 'B', 'M', 'O'])
    ask = random.choice(['nhọn', 'tù'])
    if ask == 'nhọn':
        good = random.choice([78, 82, 85, 89])
        bad1 = 90
        bad2 = random.choice([91, 95, 105])
        bad3 = 180
        noidungcauhoi = ('Cho góc $\\widehat{%s}$ là góc nhọn. Trong các số đo sau, số đo nào có thể là số đo của góc $\\widehat{%s}$?' % (v, v))
        loigiai = ('Góc nhọn có số đo lớn hơn $0^\\circ$ và nhỏ hơn $90^\\circ$. Trong bốn đáp án chỉ có $%d^\\circ$ thỏa mãn $0^\\circ < %d^\\circ < 90^\\circ$.' % (good, good))
    else:
        good = random.choice([91, 105, 128, 179])
        bad1 = random.choice([45, 75, 89])
        bad2 = 90
        bad3 = 180
        noidungcauhoi = ('Cho góc $\\widehat{%s}$ là góc tù. Trong các số đo sau, số đo nào có thể là số đo của góc $\\widehat{%s}$?' % (v, v))
        loigiai = ('Góc tù có số đo lớn hơn $90^\\circ$ và nhỏ hơn $180^\\circ$. Trong bốn đáp án chỉ có $%d^\\circ$ thỏa mãn $90^\\circ < %d^\\circ < 180^\\circ$.' % (good, good))
    da = '$%d^\\circ$' % good
    ds = ['$%d^\\circ$' % bad1, '$%d^\\circ$' % bad2, '$%d^\\circ$' % bad3]
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)

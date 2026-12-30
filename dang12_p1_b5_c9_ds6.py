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

def bt_dang12_p1_b5_c9_ds6(self):
    while True:
        a, b = random.randint(1, 6), random.randint(1, 6)
        s = a + b
        p = a * b
        if s != 7 and a != b:
            break
    even_s = (s % 2 == 0)
    gt7 = (s > 7)
    div3_p = (p % 3 == 0)
    # Construct 1 guaranteed True and 3 guaranteed False statements!
    true_opts = []
    false_opts = []
    if even_s:
        true_opts.append('Tổng số chấm trên hai con xúc xắc là số chẵn')
        false_opts.append('Tổng số chấm trên hai con xúc xắc là số lẻ')
    else:
        true_opts.append('Tổng số chấm trên hai con xúc xắc là số lẻ')
        false_opts.append('Tổng số chấm trên hai con xúc xắc là số chẵn')
    if gt7:
        false_opts.append('Tổng số chấm trên hai con xúc xắc nhỏ hơn $8$')
    else:
        false_opts.append('Tổng số chấm trên hai con xúc xắc lớn hơn $7$')
    false_opts.append('Hai con xúc xắc có số chấm bằng nhau')
    da = true_opts[0]
    ds = false_opts[:3]
    noidungcauhoi = 'Gieo đồng thời hai con xúc xắc cân đối, kết quả thu được hai mặt có số chấm là $%d$ và $%d$. Sự kiện nào sau đây \\textbf{xảy ra}?' % (a, b)
    loigiai = 'Hai mặt xuất hiện là $%d$ và $%d$ (khác nhau), có tổng $%d + %d = %d$ (là %s).' % (a, b, a, b, s, 'số chẵn' if even_s else 'số lẻ')
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)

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


def bt_dang7_p1_b5_c8_hh6(self):
    v = random.choice(['O', 'M', 'A'])
    r1, r2 = random.choice([('x', 'y'), ('m', 'n')])
    pP = random.choice(['P', 'I', 'K'])
    ask_false = random.choice([True, False])
    if ask_false:
        noidungcauhoi = ('Cho góc $%s%s%s$ không phải là góc bẹt. Khẳng định nào sau đây \\textbf{sai} về điểm trong của góc $%s%s%s$?' % (r1, v, r2, r1, v, r2))
        da = 'Điểm nằm trên hai cạnh của góc $%s%s%s$ cũng là điểm trong của góc đó' % (r1, v, r2)
        ds = [
            'Đỉnh $%s$ của góc không phải là điểm trong của góc $%s%s%s$' % (v, r1, v, r2),
            'Mọi điểm nằm bên ngoài hai cạnh của góc không phải là điểm trong của góc $%s%s%s$' % (r1, v, r2),
            'Nếu điểm $%s$ nằm giữa hai điểm lần lượt trên hai tia $%s%s, %s%s$ (khác $%s$) thì $%s$ là điểm trong của góc $%s%s%s$' % (pP, v, r1, v, r2, v, pP, r1, v, r2),
        ]
        loigiai = ('Theo quy ước trong bài học, các điểm nằm trên hai cạnh của góc và các điểm bên ngoài góc không phải là điểm trong của góc $%s%s%s$.' % (r1, v, r2))
    else:
        noidungcauhoi = ('Cho góc $%s%s%s$ không phải là góc bẹt. Phát biểu nào sau đây \\textbf{đúng}?' % (r1, v, r2))
        da = 'Các điểm nằm trên hai tia $%s%s, %s%s$ không phải là điểm trong của góc $%s%s%s$' % (v, r1, v, r2, r1, v, r2)
        ds = [
            'Chỉ có duy nhất một điểm trong của góc $%s%s%s$' % (r1, v, r2),
            'Đỉnh $%s$ là một điểm trong của góc $%s%s%s$' % (v, r1, v, r2),
            'Mọi điểm không nằm trên hai tia $%s%s, %s%s$ đều là điểm trong của góc $%s%s%s$' % (v, r1, v, r2, r1, v, r2),
        ]
        loigiai = ('Các điểm nằm trên hai cạnh của góc $%s%s%s$ (gồm cả đỉnh $%s$) và các điểm nằm bên ngoài góc không phải là điểm trong của góc $%s%s%s$.' % (r1, v, r2, v, r1, v, r2))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)

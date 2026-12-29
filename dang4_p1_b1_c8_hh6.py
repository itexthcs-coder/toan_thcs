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

def bt_dang4_p1_b1_c8_hh6(self):
    mode = random.choice(['two_points', 'two_letters'])
    if mode == 'two_points':
        p1, p2 = random.sample(['A', 'B', 'C', 'D', 'E', 'H', 'K', 'M', 'N', 'P', 'Q'], 2)
        l1, l2 = p1.lower(), p2.lower()
        noidungcauhoi = ('Đường thẳng đi qua hai điểm phân biệt $%s$ và $%s$ có thể được gọi tên là' % (p1, p2))
        da = 'Đường thẳng $%s%s$ hoặc đường thẳng $%s%s$' % (p1, p2, p2, p1)
        ds = [
            'Chỉ có duy nhất một tên gọi là đường thẳng $%s%s$' % (p1, p2),
            'Đường thẳng $%s$ hoặc đường thẳng $%s$' % (p1, p2),
            'Đường thẳng $%s%s$ hoặc đường thẳng $%s%s$' % (l1, l2, l2, l1),
        ]
        loigiai = ('Đường thẳng đi qua hai điểm phân biệt $%s$ và $%s$ được kí hiệu là đường thẳng $%s%s$ hoặc đường thẳng $%s%s$ (dùng chữ cái in hoa).' % (p1, p2, p1, p2, p2, p1))
    else:
        pair = random.choice([('x', 'y'), ('u', 'v'), ('m', 'n'), ('a', 'b'), ('p', 'q')])
        x1, y1 = pair[0], pair[1]
        X1, Y1 = x1.upper(), y1.upper()
        noidungcauhoi = ('Khi viết hai chữ cái thường $%s$ và $%s$ về hai phía của một đường thẳng, ta có thể gọi tên đường thẳng đó là' % (x1, y1))
        da = 'Đường thẳng $%s%s$ hoặc đường thẳng $%s%s$' % (x1, y1, y1, x1)
        ds = [
            'Đường thẳng $%s%s$ hoặc đường thẳng $%s%s$' % (X1, Y1, Y1, X1),
            'Chỉ gọi được là đường thẳng $%s%s$' % (x1, y1),
            'Hai đường thẳng phân biệt $%s$ và $%s$' % (x1, y1),
        ]
        loigiai = ('Khi dùng hai chữ cái thường $%s$ và $%s$ để đặt tên cho một đường thẳng, ta có thể đọc là đường thẳng $%s%s$ hoặc đường thẳng $%s%s$.' % (x1, y1, x1, y1, y1, x1))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)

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
    assert len(unique_ds) == 3, 'Need 3 distinct distractors, got ' + str(unique_ds)
    opts = ['\\True ' + str(da), str(unique_ds[0]), str(unique_ds[1]), str(unique_ds[2])]
    random.shuffle(opts)
    dapan = '\\choice \n{' + opts[0] + '}\n{' + opts[1] + '}\n{' + opts[2] + '}\n{' + opts[3] + '}\n'
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n' + str(dapan) +
            '\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')
def bt_dang2_p1_b6_c9_ds6(self):
    mode = random.choice([0, 1, 2])
    if mode == 0:
        da = 'Sự kiện đó không bao giờ xảy ra'
        ds = [
            'Sự kiện đó chắc chắn xảy ra',
            'Sự kiện đó xảy ra một nửa số lần thử',
            'Sự kiện đó có khả năng xảy ra rất cao',
        ]
        noidungcauhoi = 'Trong một thí nghiệm, khả năng xảy ra của một sự kiện bằng $0$ (hay $0\\%$) có nghĩa là gì?'
        loigiai = 'Khả năng xảy ra của một sự kiện bằng $0$ (hay $0\\%$) có nghĩa là sự kiện đó không bao giờ xảy ra.'
    elif mode == 1:
        da = 'Sự kiện đó chắc chắn xảy ra'
        ds = [
            'Sự kiện đó không bao giờ xảy ra',
            'Sự kiện đó chỉ xảy ra đúng $1$ lần',
            'Sự kiện đó có thể xảy ra hoặc không xảy ra',
        ]
        noidungcauhoi = 'Trong một thí nghiệm, khả năng xảy ra của một sự kiện bằng $1$ (hay $100\\%$) có nghĩa là gì?'
        loigiai = 'Khả năng xảy ra của một sự kiện bằng $1$ (hay $100\\%$) có nghĩa là sự kiện đó luôn (chắc chắn) xảy ra.'
    else:
        da = 'Từ $0$ đến $1$'
        ds = [
            'Từ $-1$ đến $1$',
            'Từ $1$ đến $100$',
            'Lớn hơn $1$',
        ]
        noidungcauhoi = 'Khả năng xảy ra một sự kiện trong thí nghiệm hoặc trò chơi được biểu diễn bằng một con số nằm trong phạm vi nào?'
        loigiai = 'Khả năng xảy ra một sự kiện luôn được biểu diễn bằng một con số từ $0$ đến $1$.'
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)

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


def bt_dang3_p1_b6_c8_hh6(self):
    mode = random.choice([1, 2])
    if mode == 1:
        noidungcauhoi = 'Phát biểu nào sau đây đúng về số đo của một góc?'
        da = 'Mỗi góc có một số đo và số đo của một góc không vượt quá $180^\\circ$'
        ds = [
            'Mỗi góc có nhiều số đo khác nhau và luôn nhỏ hơn $90^\\circ$',
            'Số đo của một góc có thể lớn hơn $180^\\circ$ và nhỏ hơn $360^\\circ$',
            'Chỉ có góc nhọn và góc vuông mới có số đo xác định',
        ]
        loigiai = 'Theo bài học, mỗi góc có một số đo và số đo của một góc không vượt quá $180^\\circ$.'
    else:
        lim = random.choice([180, 90])
        if lim == 180:
            noidungcauhoi = 'Giá trị nào sau đây \\textbf{không thể} là số đo của một góc (theo phạm vi số đo góc đã học)?'
            bad = random.choice([185, 190, 200, 215, 240])
            da = '$%d^\\circ$' % bad
            goods = random.sample([25, 60, 90, 120, 145, 175, 180], 3)
            ds = ['$%d^\\circ$' % g for g in goods]
            loigiai = ('Vì số đo của một góc không vượt quá $180^\\circ$ nên $%d^\\circ$ không thể là số đo của một góc.' % bad)
        else:
            noidungcauhoi = 'Trong các số đo dưới đây, số đo nào lớn nhất mà một góc có thể đạt tới theo kiến thức bài học?'
            da = '$180^\\circ$'
            ds = ['$90^\\circ$', '$179^\\circ$', '$360^\\circ$']
            loigiai = 'Mỗi góc có một số đo và số đo của một góc không vượt quá $180^\\circ$, trong đó góc bẹt có số đo bằng $180^\\circ$.'
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)

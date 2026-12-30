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


def bt_dang20_p1_b6_c8_hh6(self):
    mode = random.choice(['max_nhon', 'min_tu', 'max_tu', 'min_nhon'])
    if mode == 'max_nhon':
        noidungcauhoi = 'Số đo góc lớn nhất có thể của một góc nhọn (tính theo số tự nhiên độ) là bao nhiêu?'
        da = '$89^\\circ$'
        ds = ['$90^\\circ$', '$88^\\circ$', '$91^\\circ$']
        loigiai = 'Góc nhọn có số đo lớn hơn $0^\\circ$ và nhỏ hơn $90^\\circ$. Vì số đo là số tự nhiên độ nên giá trị lớn nhất là $89^\\circ$.'
    elif mode == 'min_tu':
        noidungcauhoi = 'Số đo góc nhỏ nhất có thể của một góc tù (tính theo số tự nhiên độ) là bao nhiêu?'
        da = '$91^\\circ$'
        ds = ['$90^\\circ$', '$89^\\circ$', '$92^\\circ$']
        loigiai = 'Góc tù có số đo lớn hơn $90^\\circ$ và nhỏ hơn $180^\\circ$. Vì số đo là số tự nhiên độ nên giá trị nhỏ nhất là $91^\\circ$.'
    elif mode == 'max_tu':
        noidungcauhoi = 'Số đo góc lớn nhất có thể của một góc tù (tính theo số tự nhiên độ) là bao nhiêu?'
        da = '$179^\\circ$'
        ds = ['$180^\\circ$', '$178^\\circ$', '$91^\\circ$']
        loigiai = 'Góc tù có số đo lớn hơn $90^\\circ$ và nhỏ hơn $180^\\circ$. Vì số đo là số tự nhiên độ nên giá trị lớn nhất là $179^\\circ$.'
    else:
        noidungcauhoi = 'Số đo góc nhỏ nhất có thể của một góc nhọn (tính theo số tự nhiên độ) là bao nhiêu?'
        da = '$1^\\circ$'
        ds = ['$0^\\circ$', '$2^\\circ$', '$10^\\circ$']
        loigiai = 'Góc nhọn có số đo lớn hơn $0^\\circ$ và nhỏ hơn $90^\\circ$. Vì số đo là số tự nhiên độ nên giá trị nhỏ nhất là $1^\\circ$.'
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)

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


def bt_dang1_p1_b6_c8_hh6(self):
    mode = random.choice([1, 2, 3])
    if mode == 1:
        noidungcauhoi = 'Đơn vị đo góc thường dùng được giới thiệu trong bài học là đơn vị nào sau đây?'
        da = 'Độ (kí hiệu là $^\\circ$)'
        ds = [
            'Xentimét (kí hiệu là $\\text{cm}$)',
            'Mét (kí hiệu là $\\text{m}$)',
            'Milimét (kí hiệu là $\\text{mm}$)',
        ]
        loigiai = 'Thước đo góc đơn giản là một nửa hình tròn được chia thành $180$ phần bằng nhau, mỗi góc nhỏ ứng với một đơn vị đo góc gọi là độ (kí hiệu là $^\\circ$).'
    elif mode == 2:
        noidungcauhoi = 'Thước đo góc đơn giản nhất có dạng một nửa hình tròn được chia thành bao nhiêu phần bằng nhau ứng với các góc bằng nhau?'
        da = '$180$ phần bằng nhau'
        ds = [
            '$90$ phần bằng nhau',
            '$100$ phần bằng nhau',
            '$360$ phần bằng nhau',
        ]
        loigiai = 'Theo phần Em có biết trong bài học, thước đo góc đơn giản là một nửa hình tròn được chia thành $180$ phần bằng nhau bởi các vạch, ứng với $180$ góc bằng nhau.'
    else:
        noidungcauhoi = 'Trên thước đo góc đơn giản dạng nửa hình tròn, các số đo được ghi từ vạch nhỏ nhất đến vạch lớn nhất là:'
        da = 'Từ $0$ đến $180$'
        ds = [
            'Từ $0$ đến $90$',
            'Từ $0$ đến $100$',
            'Từ $1$ đến $360$',
        ]
        loigiai = 'Trên thước đo góc đơn giản có ghi các số từ $0$ (độ) đến $180$ (độ), tâm của nửa hình tròn là tâm của thước.'
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)

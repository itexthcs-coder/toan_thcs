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

def bt_dang11_p1_b5_c9_ds6(self):
    mode = random.choice(['sum', 'diff'])
    if mode == 'sum':
        noidungcauhoi = 'Gieo đồng thời hai con xúc xắc cân đối $6$ mặt và tính tổng số chấm xuất hiện trên cả hai mặt. Có bao nhiêu giá trị khác nhau có thể xảy ra cho tổng này?'
        da = '$11$ giá trị'
        ds = ['$12$ giá trị', '$10$ giá trị', '$6$ giá trị']
        lg = 'Tổng số chấm nhỏ nhất là $1 + 1 = 2$ và lớn nhất là $6 + 6 = 12$. Từ $2$ đến $12$ có $12 - 2 + 1 = 11$ giá trị nguyên có thể.'
    else:
        noidungcauhoi = 'Gieo đồng thời hai con xúc xắc cân đối $6$ mặt rồi lấy số chấm lớn hơn trừ số chấm nhỏ hơn (bằng $0$ nếu hai mặt bằng nhau). Tập hợp các giá trị có thể của hiệu này là gì?'
        da = '$\\{0; 1; 2; 3; 4; 5\\}$'
        ds = ['$\\{1; 2; 3; 4; 5\\}$', '$\\{0; 1; 2; 3; 4; 5; 6\\}$', '$\\{1; 2; 3; 4; 5; 6\\}$']
        lg = 'Hiệu nhỏ nhất là $1 - 1 = 0$ (hai mặt bằng nhau) và lớn nhất là $6 - 1 = 5$, nên tập kết quả có thể là $\\{0; 1; 2; 3; 4; 5\\}$.'
    return _p1_wrap(noidungcauhoi, da, ds, lg)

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


def bt_dang2_p1_b3_c9_ds6(self):
    mode = random.choice([1, 2])
    if mode == 1:
        noidungcauhoi = 'Khi số liệu của các đối tượng trong bảng thống kê là những số lớn hoặc lẻ nhau (như $27, 32, 35$), vì sao nên dùng biểu đồ cột thay cho biểu đồ tranh?'
        da = 'Vì biểu đồ cột thể hiện chính xác số liệu qua chiều cao cột mà không gặp bất tiện khi chia nhỏ biểu tượng'
        ds = [
            'Vì biểu đồ cột không cần dùng đến các trục tọa độ và vạch chia',
            'Vì biểu đồ tranh không thể vẽ được khi có từ ba đối tượng trở lên',
            'Vì biểu đồ cột chỉ dùng được cho các số nguyên tố',
        ]
        loigiai = 'Với các số liệu lớn hoặc không có ước chung lớn thuận tiện (như $27, 32, 35$), biểu đồ tranh sẽ phải vẽ rất nhiều hình hoặc khó chia biểu tượng lẻ; biểu đồ cột giúp biểu diễn trực quan và chính xác.'
    else:
        noidungcauhoi = 'Biểu đồ thanh ngang (so với biểu đồ cột thẳng đứng) có đặc điểm nào sau đây?'
        da = 'Các thanh hình chữ nhật nằm ngang: trục đứng ghi đối tượng, trục ngang ghi số liệu'
        ds = [
            'Không thể biểu diễn cùng một bảng số liệu với biểu đồ cột',
            'Các hình chữ nhật vẫn dựng thẳng đứng nhưng bỏ trục ngang',
            'Mỗi thanh có độ dài không phụ thuộc vào số liệu thống kê',
        ]
        loigiai = 'Biểu đồ thanh ngang chuyển trục đối tượng sang trục đứng và trục số liệu sang trục ngang, độ dài mỗi thanh nằm ngang biểu thị số liệu.'
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)

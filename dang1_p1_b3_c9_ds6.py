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


def bt_dang1_p1_b3_c9_ds6(self):
    mode = random.choice([1, 2, 3])
    if mode == 1:
        noidungcauhoi = 'Trong các bước vẽ biểu đồ cột, hai hình chữ nhật biểu diễn hai đối tượng khác nhau phải thỏa mãn điều kiện hình học nào sau đây?'
        da = 'Có chiều rộng bằng nhau và chiều cao biểu thị số liệu tương ứng'
        ds = [
            'Có chiều cao bằng nhau còn chiều rộng thay đổi theo số liệu',
            'Có diện tích bằng nhau bất kể số liệu lớn hay nhỏ',
            'Phải ghép sát liền nhau không có khoảng cách và khác độ rộng',
        ]
        loigiai = 'Khi vẽ biểu đồ cột, các cột hình chữ nhật có chiều rộng bằng nhau, còn chiều cao của mỗi cột bằng đúng số liệu của đối tượng tương ứng.'
    elif mode == 2:
        noidungcauhoi = 'Trên một biểu đồ cột thông thường (các cột dựng thẳng đứng), trục đứng và trục ngang lần lượt biểu diễn thông tin gì?'
        da = 'Trục ngang biểu diễn các đối tượng, trục đứng biểu diễn số liệu'
        ds = [
            'Trục ngang biểu diễn số liệu, trục đứng biểu diễn các đối tượng',
            'Cả hai trục đều chỉ ghi tên các đối tượng',
            'Trục đứng chỉ ghi tỉ lệ phần trăm, không ghi được số lượng',
        ]
        loigiai = 'Theo quy trình vẽ biểu đồ cột chuẩn, trục ngang biểu diễn các đối tượng (nhóm), còn trục đứng biểu diễn số liệu tương ứng.'
    else:
        noidungcauhoi = 'Bước cuối cùng để hoàn thiện biểu đồ cột sau khi đã vẽ đầy đủ các cột chữ nhật là gì?'
        da = 'Đặt tên cho biểu đồ, ghi chú thích (tên trục, đơn vị, số trên đầu cột nếu cần)'
        ds = [
            'Xóa bỏ các vạch chia trên trục đứng và trục ngang',
            'Thay đổi độ rộng các cột sao cho cột lớn hơn thì rộng hơn',
            'Đảo ngược vị trí trục đứng và trục ngang cho nhau',
        ]
        loigiai = 'Bước hoàn thiện biểu đồ cột gồm đặt tên biểu đồ, ghi chú thích rõ ràng để người đọc dễ dàng khai thác thông tin.'
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)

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


def bt_dang1_p1_b2_c9_ds6(self):
    mode = random.choice([1, 2, 3])
    if mode == 1:
        noidungcauhoi = 'Phát biểu nào sau đây đúng nhất về vai trò của bảng thống kê?'
        da = 'Giúp trình bày dữ liệu một cách gọn gàng, rõ ràng và dễ quan sát, so sánh'
        ds = [
            'Chỉ dùng để thay thế hoàn toàn mọi phép tính số học',
            'Chỉ ghi được các dữ liệu không phải là số',
            'Không thể thể hiện được giá trị lớn nhất hay nhỏ nhất',
        ]
        loigiai = 'Bảng thống kê giúp sắp xếp, trình bày dữ liệu thu thập được một cách khoa học, gọn gàng, giúp dễ dàng nhận ra các đặc trưng (lớn nhất, nhỏ nhất, tổng số liệu...).'
    elif mode == 2:
        noidungcauhoi = 'Trong một bảng thống kê đầy đủ về số lượng các đối tượng toán học, thông tin nào thường được thể hiện?'
        da = 'Tên các đối tượng (hoặc nhóm) và số lượng tương ứng của từng đối tượng'
        ds = [
            'Chỉ ghi tổng cộng của tất cả các đối tượng mà không phân chia nhóm',
            'Chỉ liệt kê ngẫu nhiên dãy dữ liệu thô chưa đếm',
            'Bắt buộc chỉ có đúng hai cột và hai hàng',
        ]
        loigiai = 'Bảng thống kê gồm danh sách các đối tượng (hoặc nhóm đối tượng) kèm theo số liệu hoặc thông tin đặc trưng tương ứng.'
    else:
        noidungcauhoi = 'Khi thu được một dãy dữ liệu thô gồm nhiều kí tự lặp lại nhiều lần, bước đầu tiên để biết ngay kí tự nào xuất hiện nhiều nhất là gì?'
        da = 'Đếm số lần xuất hiện của mỗi kí tự và lập bảng thống kê'
        ds = [
            'Xóa bớt các kí tự trùng nhau trong dãy ban đầu',
            'Sắp xếp lại bảng chữ cái theo thứ tự ngược rồi bỏ qua số lượng',
            'Cộng tất cả các vị trí đứng của kí tự lại với nhau',
        ]
        loigiai = 'Để biết ngay giá trị hoặc kí tự nào xuất hiện nhiều nhất từ dãy dữ liệu thô, ta kiểm đếm số lần xuất hiện của từng loại rồi lập bảng thống kê.'
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)

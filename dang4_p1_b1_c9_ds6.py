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


def bt_dang4_p1_b1_c9_ds6(self):
    mode = random.choice([1, 2])
    if mode == 1:
        noidungcauhoi = 'Trong bài học, những cách nào sau đây dùng để thu thập dữ liệu trực tiếp hoặc gián tiếp?'
        da = 'Quan sát, làm thí nghiệm, lập phiếu hỏi hoặc thu thập từ các nguồn có sẵn'
        ds = [
            'Chỉ có thể thu thập bằng cách làm thí nghiệm đo đạc',
            'Chỉ dùng phép cộng và phép nhân các số tự nhiên',
            'Vẽ đồ thị trước rồi mới tìm cách bịa ra số liệu',
        ]
        loigiai = 'Theo bài học, có nhiều cách để thu thập dữ liệu như: quan sát, làm thí nghiệm, lập phiếu hỏi, hay thu thập từ những nguồn có sẵn như sách báo, trang web,...'
    else:
        act, method, wrong_m = random.choice([
            ('Tung một đồng xu $20$ lần và ghi lại số lần xuất hiện mặt sấp, mặt ngửa', 'Làm thí nghiệm', ['Lập phiếu hỏi', 'Thu thập từ nguồn có sẵn', 'Ước lượng bằng mắt không cần làm']),
            ('Gieo một con xúc xắc $30$ lần và ghi lại số chấm xuất hiện mỗi lần', 'Làm thí nghiệm', ['Lập phiếu hỏi', 'Thu thập từ sách báo', 'Tra cứu văn bản có sẵn']),
            ('Đếm trực tiếp số góc vuông trên một bảng hình vẽ cho sẵn', 'Quan sát', ['Làm thí nghiệm', 'Lập phiếu hỏi', 'Gieo đồng xu']),
            ('Phát phiếu có các ô tích chọn để lấy ý kiến của các thành viên trong nhóm', 'Lập phiếu hỏi', ['Làm thí nghiệm', 'Thu thập từ trang web', 'Gieo xúc xắc']),
        ])
        noidungcauhoi = ('Hoạt động "%s" thuộc phương pháp thu thập dữ liệu nào sau đây?' % act)
        da = method
        ds = wrong_m
        loigiai = ('Hoạt động "%s" là phương pháp \\textbf{%s}.' % (act, method.lower()))
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)

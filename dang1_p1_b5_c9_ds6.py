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

def bt_dang1_p1_b5_c9_ds6(self):
    bank = [
        (
            'Khi thực hiện một phép thử ngẫu nhiên (như gieo một con xúc xắc hay tung một đồng xu), các kết quả của phép thử có thể xảy ra được gọi là gì?',
            'Kết quả có thể',
            ['Kết quả duy nhất', 'Giá trị trung bình', 'Tần suất cố định'],
            'Các kết quả có thể xuất hiện của một trò chơi hay thí nghiệm gọi là kết quả có thể.'
        ),
        (
            'Phát biểu nào sau đây đúng khi nói về tính chất của một phép thử ngẫu nhiên đơn giản?',
            'Không thể đoán chắc chắn kết quả nào sẽ xảy ra trước khi thực hiện phép thử, nhưng liệt kê được tập các kết quả có thể',
            ['Luôn biết chính xác kết quả sẽ xảy ra trước mỗi lần thử', 'Không thể liệt kê được các kết quả có thể xảy ra', 'Mỗi phép thử luôn chỉ có duy nhất một kết quả'],
            'Đặc trưng của phép thử ngẫu nhiên là không đoán trước được kết quả cụ thể của mỗi lần thử, nhưng xác định được tập các kết quả có thể.'
        ),
        (
            'Trong một phép thử ngẫu nhiên, nhận định nào sau đây là đúng về một sự kiện?',
            'Một sự kiện có thể xảy ra hoặc không xảy ra tùy thuộc vào kết quả của phép thử',
            ['Mọi sự kiện trong phép thử đều luôn chắc chắn xảy ra', 'Một sự kiện chỉ xuất hiện khi phép thử kết thúc với đúng một giá trị duy nhất bằng $0$', 'Sự kiện và kết quả có thể luôn luôn trùng khớp hoàn toàn nhau'],
            'Khi thực hiện trò chơi hoặc thí nghiệm, một sự kiện có thể xảy ra hoặc không xảy ra tùy thuộc vào kết quả thu được.'
        ),
    ]
    q, da, ds, lg = random.choice(bank)
    return _p1_wrap(q, da, ds, lg)

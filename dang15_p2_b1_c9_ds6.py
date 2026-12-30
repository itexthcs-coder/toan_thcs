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


def _build_tfn_content(noidungcauhoi, pairs):
    while True:
        chosen = [random.choice(p) for p in pairs]
        cnt = sum(1 for o, _ in chosen if o.startswith('\\True '))
        if 1 <= cnt <= 3:
            break
    random.shuffle(chosen)
    sa = [o for o, _ in chosen]
    ss = [lg for _, lg in chosen]
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n' +
            '\\choiceTFn \n' +
            '{' + str(sa[0]) + '}\n' +
            '{' + str(sa[1]) + '}\n' +
            '{' + str(sa[2]) + '}\n' +
            '{' + str(sa[3]) + '}\n' +
            '\\loigiai{ \n' +
            '\\begin{enumEX}[a)]{1} \n' +
            '\\item ' + str(ss[0]) + '\n' +
            '\\item ' + str(ss[1]) + '\n' +
            '\\item ' + str(ss[2]) + '\n' +
            '\\item ' + str(ss[3]) + '\n' +
            '\\end{enumEX}} \n' +
            '\\end{ex}\n \\end{minipage}\n\n')


def bt_dang15_p2_b1_c9_ds6(self):
    noidungcauhoi = 'Xét tính khách quan, hợp lí của cách thu thập dữ liệu trong các tình huống thống kê sau:'
    p1 = (
        ('\\True Khi điều tra lỗi vi phạm dễ khiến người được hỏi e ngại, cách quan sát trực tiếp (hoặc ghi hình) khách quan hơn hỏi trực tiếp',
         'Đúng. Hỏi trực tiếp người vi phạm dễ trả lời không trung thực; quan sát trực tiếp phản ánh đúng thực tế hơn.'),
        ('Hỏi trực tiếp từng cá nhân xem họ có mắc lỗi không luôn cho kết quả chính xác $100\\%$',
         'Sai. Người được hỏi có thể giấu lỗi hoặc trả lời không trung thực.'),
    )
    p2 = (
        ('\\True Số liệu thu thập được từ việc đếm có thể là số tự nhiên nhưng không thể là số âm',
         'Đúng. Kết quả của phép đếm số lượng đối tượng luôn lớn hơn hoặc bằng $0$ và nguyên.'),
        ('Khi thu thập dữ liệu bằng cách lập phiếu hỏi, dữ liệu thu về chắc chắn luôn là số liệu',
         'Sai. Phiếu hỏi có thể thu về dữ liệu không phải là số (như tên món ăn, phương tiện, ý kiến lựa chọn).'),
    )
    p3 = (
        ('\\True Để bảng dữ liệu không thiếu thông tin khi khảo sát ý kiến đa dạng, phiếu hỏi thường có thêm mục "Ý kiến khác" hoặc "Cách làm khác"',
         'Đúng. Như mẫu Phiếu hỏi trong bài học, có thêm phương án "Cách làm khác" để bao quát hết lựa chọn của người trả lời.'),
        ('Phiếu hỏi hợp lí là phiếu chỉ có duy nhất $1$ ô lựa chọn để bắt buộc mọi người chọn giống nhau',
         'Sai. Phiếu hỏi cần có đầy đủ các phương án hợp lí để người được hỏi chọn.'),
    )
    p4 = (
        ('\\True Một bảng thống kê gồm $2$ cột dữ liệu bằng chữ và $2$ cột số liệu vẫn là một bảng thống kê hợp lệ',
         'Đúng. Ví dụ bảng Dự báo thời tiết hay bảng Hoa điểm tốt đều kết hợp cả dữ liệu chữ (tên/ngày) và số liệu.'),
        ('Nếu một dãy dữ liệu hoàn toàn là số thì không có cách nào kiểm tra được nó có hợp lí hay không',
         'Sai. Ta luôn kiểm tra được tính hợp lí dựa vào đơn vị đo, miền giá trị tự nhiên/dương, giới hạn trên hay tổng số đối tượng.'),
    )
    return _build_tfn_content(noidungcauhoi, [p1, p2, p3, p4])

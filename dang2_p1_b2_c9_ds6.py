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


def bt_dang2_p1_b2_c9_ds6(self):
    mode = random.choice([1, 2, 3])
    if mode == 1:
        k = random.choice([2, 4, 5, 10])
        noidungcauhoi = 'Trên một biểu đồ tranh, người ta quy ước mỗi biểu tượng $\\bullet$ ứng với $%d$ đơn vị. Quy ước đó dùng để làm gì?' % k
        da = 'Cho biết một biểu tượng đại diện cho số lượng bằng $%d$' % k
        ds = [
            'Cho biết có tất cả đúng $%d$ đối tượng được thống kê' % k,
            'Cho biết mỗi hàng chỉ được vẽ tối đa $%d$ biểu tượng' % k,
            'Cho biết tổng tất cả các hàng luôn bằng $%d$' % k,
        ]
        loigiai = 'Dòng chú thích trên biểu đồ tranh quy định giá trị quy đổi của một biểu tượng (mỗi $\\bullet$ ứng với $%d$ đơn vị).' % k
    elif mode == 2:
        k = random.choice([4, 6, 8, 10])
        noidungcauhoi = 'Trong một biểu đồ tranh, một biểu tượng nguyên ứng với $%d$ đơn vị. Vậy nửa biểu tượng ứng với bao nhiêu đơn vị?' % k
        da = '$%d$ đơn vị' % (k // 2)
        ds = [
            '$%d$ đơn vị' % k,
            '$%d$ đơn vị' % (k * 2),
            '$1$ đơn vị',
        ]
        loigiai = 'Vì một biểu tượng nguyên ứng với $%d$ đơn vị nên nửa biểu tượng ứng với $%d : 2 = %d$ đơn vị.' % (k, k, k // 2)
    else:
        noidungcauhoi = 'Ưu điểm nổi bật của biểu đồ tranh so với việc chỉ liệt kê dãy số liệu dài là gì?'
        da = 'Giúp người đọc hình dung trực quan, nhanh chóng so sánh sự hơn kém giữa các nhóm'
        ds = [
            'Luôn giúp biểu diễn mọi số thập phân có nhiều chữ số chính xác tuyệt đối',
            'Không cần ghi dòng chú thích giá trị của mỗi biểu tượng',
            'Chỉ dùng được cho đúng hai đối tượng trở xuống',
        ]
        loigiai = 'Biểu đồ tranh dùng các biểu tượng lặp lại để tạo cái nhìn trực quan, dễ dàng so sánh mức độ nhiều ít giữa các đối tượng.'
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)

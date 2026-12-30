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

def bt_dang1_p1_b4_c9_ds6(self):
    bank = [
        (
            'Khi ghép hai biểu đồ cột có cùng các nhóm trên trục ngang thành một biểu đồ mới để dễ so sánh trực quan, biểu đồ mới đó được gọi là gì?',
            'Biểu đồ cột kép',
            ['Biểu đồ tranh', 'Biểu đồ đoạn thẳng', 'Biểu đồ hình quạt tròn'],
            'Ghép hai biểu đồ cột có cùng trục ngang và cùng đơn vị đo tạo thành biểu đồ cột kép.'
        ),
        (
            'Khi vẽ biểu đồ cột kép cho bảng số liệu hai dãy giá trị trên cùng một trục ngang, hai hình chữ nhật ứng với mỗi đối tượng cần được vẽ như thế nào?',
            'Đặt cạnh nhau và có chiều rộng bằng nhau',
            ['Chồng lên nhau thành một cột duy nhất', 'Có chiều rộng tỉ lệ với giá trị số liệu', 'Đặt cách xa nhau và có chiều rộng khác nhau'],
            'Trong biểu đồ cột kép, tại mỗi đối tượng trên trục ngang, ta vẽ hai hình chữ nhật đặt cạnh nhau có chiều rộng bằng nhau.'
        ),
        (
            'Để người đọc phân biệt được hai dãy số liệu trong biểu đồ cột kép, bước hoàn thiện cần thiết là gì?',
            'Tô màu hoặc gạch chéo khác nhau cho hai dãy cột và ghi chú thích rõ ràng',
            ['Vẽ hai dãy cột có chiều rộng khác nhau và bỏ qua chú thích', 'Chỉ ghi số liệu lên một dãy cột và để trống dãy còn lại', 'Vẽ tất cả các cột giống hệt nhau hoàn toàn'],
            'Cần phân biệt hai dãy cột bằng màu sắc hoặc kí hiệu gạch chéo khác nhau kèm phần chú thích tương ứng.'
        ),
        (
            'Mục đích chính của việc sử dụng biểu đồ cột kép thay vì hai biểu đồ cột đơn tách rời là gì?',
            'So sánh trực tiếp sự chênh lệch giữa hai dãy số liệu tại từng hạng mục',
            ['Giảm số lượng trục tọa độ xuống chỉ còn một trục', 'Thay thế hoàn toàn việc cần sử dụng bảng thống kê số liệu', 'Biểu diễn duy nhất một dãy số nguyên âm'],
            'Biểu đồ cột kép giúp đặt hai cột tương ứng cạnh nhau để quan sát và so sánh trực quan hai dãy số liệu tại mỗi hạng mục.'
        ),
    ]
    q, da, ds, lg = random.choice(bank)
    return _p1_wrap(q, da, ds, lg)

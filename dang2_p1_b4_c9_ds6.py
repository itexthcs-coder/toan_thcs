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

def bt_dang2_p1_b4_c9_ds6(self):
    bank = [
        (
            'Trong biểu đồ thanh ngang kép, hai hình chữ nhật cạnh nhau ứng với mỗi hạng mục được đặt theo phương nào?',
            'Theo phương nằm ngang, hướng từ trái sang phải',
            ['Theo phương thẳng đứng, hướng từ dưới lên trên', 'Theo phương chéo một góc $45^\\circ$', 'Nối liền thành đường gấp khúc khép kín'],
            'Biểu đồ thanh ngang kép vẽ các cặp hình chữ nhật nằm ngang song song với trục giá trị nằm ngang.'
        ),
        (
            'Khi vẽ biểu đồ cột kép cho hai dãy số đều nằm quanh giá trị từ $145$ đến $175$, để thấy rõ phần chênh lệch giữa hai dãy trên trục đứng ta nên làm gì?',
            'Thu gọn đoạn từ gốc $0$ đến mốc $145$ trên trục đứng',
            ['Bỏ hẳn gốc $0$ và không vẽ trục đứng', 'Chia vạch trục đứng mỗi khoảng là $100$ đơn vị', 'Vẽ hai trục ngang hoàn toàn tách biệt nhau'],
            'Khi các số liệu đều lớn và gần nhau, việc thu gọn đoạn từ gốc $0$ đến mốc $145$ giúp thể hiện rõ sự khác biệt chiều cao giữa các cột.'
        ),
        (
            'Cho bảng thống kê hai chiều gồm hai nhóm $I, II$ theo hai mốc thời gian $T_1, T_2$. Để so sánh trực quan sự thay đổi từ $T_1$ sang $T_2$ tại từng nhóm $I, II$, ta nên chọn cách ghép cột kép nào?',
            'Đặt nhóm $I, II$ trên trục ngang và mỗi nhóm gồm hai cột $T_1, T_2$ cạnh nhau',
            ['Chỉ vẽ biểu đồ cột đơn cho riêng nhóm $I$ tại hai mốc', 'Đặt các giá trị số lên trục ngang và đặt tên nhóm lên trục đứng không có cặp cột', 'Vẽ tách riêng bốn biểu đồ tròn rời nhau'],
            'Khi đặt tên nhóm trên trục ngang và đặt hai cột $T_1, T_2$ kề nhau trong mỗi cặp, ta dễ dàng so sánh sự thay đổi qua hai mốc tại từng nhóm.'
        ),
    ]
    q, da, ds, lg = random.choice(bank)
    return _p1_wrap(q, da, ds, lg)

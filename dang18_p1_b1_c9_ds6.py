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


def bt_dang18_p1_b1_c9_ds6(self):
    mode = random.choice([1, 2, 3])
    if mode == 1:
        noidungcauhoi = 'Để thống kê tỉ lệ lỗi vi phạm trong một tập hợp lớn mà đối tượng có tâm lí e ngại nói thật nếu được phỏng vấn trực tiếp, phương pháp nào sau đây thu được dữ liệu chính xác và khách quan hơn?'
        da = 'Quan sát trực tiếp (hoặc ghi hình kiểm đếm)'
        ds = [
            'Hỏi trực tiếp từng đối tượng xem họ có vi phạm không',
            'Tự ước lượng con số mà không cần quan sát',
            'Gieo đồng xu để đoán kết quả',
        ]
        loigiai = 'Theo phần Tranh luận trong bài học, khi hỏi trực tiếp đối tượng có thể trả lời không trung thực; vì vậy quan sát trực tiếp (như đặt thiết bị ghi hình) cho dữ liệu khách quan và chính xác hơn.'
    elif mode == 2:
        noidungcauhoi = 'Để thu thập dữ liệu về tần suất xuất hiện của từng chữ số trong dãy $100$ chữ số thập phân đầu tiên của một hằng số đã công bố trên tài liệu, cách nào phù hợp nhất?'
        da = 'Thu thập từ nguồn có sẵn (tài liệu, sách báo, trang web)'
        ds = [
            'Làm thí nghiệm gieo con xúc xắc',
            'Lập phiếu hỏi khảo sát ý kiến',
            'Đo chiều dài bằng thước thẳng',
        ]
        loigiai = 'Các chữ số của hằng số đã được công bố sẵn trong sách hoặc trang web nên phương pháp phù hợp nhất là thu thập từ nguồn có sẵn.'
    else:
        noidungcauhoi = 'Để thu thập dữ liệu về số lần mặt sấp xuất hiện khi gieo đồng xu $50$ lần, ta cần dùng phương pháp nào?'
        da = 'Làm thí nghiệm và ghi chép kết quả'
        ds = [
            'Lập phiếu hỏi các bạn khác',
            'Tìm trên bảng dự báo thời tiết',
            'Không cần gieo, chỉ cần tính nhẩm',
        ]
        loigiai = 'Để biết kết quả khi gieo đồng xu nhiều lần, ta phải tiến hành làm thí nghiệm (gieo đồng xu và ghi kết quả từng lần).'
    return _p1_wrap(noidungcauhoi, da, ds, loigiai)

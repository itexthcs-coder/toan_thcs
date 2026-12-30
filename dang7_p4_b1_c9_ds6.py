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


def _p4_wrap(noidungcauhoi, loigiai):
    return ('\\begin{minipage}{\\textwidth} \n' +
            '\\begin{ex}\n' + str(noidungcauhoi) + '\n\\loigiai{ \n' + str(loigiai) + '}\n' +
            '\\end{ex}\n \\end{minipage} \n\n')


def bt_dang7_p4_b1_c9_ds6(self):
    n_toss = random.choice([30, 40, 50])
    noidungcauhoi = (
        'Để thu thập dữ liệu cho ba mục tiêu nghiên cứu dưới đây, em hãy đề xuất phương pháp thu thập dữ liệu phù hợp nhất (trong các cách: quan sát, làm thí nghiệm, lập phiếu hỏi, thu thập từ nguồn có sẵn) và giải thích ngắn gọn lí do:\n'
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Mục tiêu $1$: Tìm tỉ lệ mặt sấp xuất hiện khi gieo một đồng xu cân đối $%d$ lần.\n'
        '\\item Mục tiêu $2$: Thống kê số lượng các số nguyên tố có hai chữ số đã được liệt kê trong bảng số nguyên tố của sách giáo khoa.\n'
        '\\item Mục tiêu $3$: Đếm số góc nhọn, góc vuông và góc tù xuất hiện trên một tập hợp $10$ hình vẽ đa giác khác nhau; và lấy ý kiến $35$ bạn về phương pháp giải ưa thích.\n'
        '\\end{enumEX}'
    ) % n_toss
    loigiai = (
        '\\begin{enumEX}[a)]{1}\n'
        '\\item Mục tiêu $1$: Dùng phương pháp \\textbf{làm thí nghiệm} (trực tiếp gieo đồng xu $%d$ lần và ghi vạch kiểm đếm kết quả từng lần).\n'
        '\\item Mục tiêu $2$: Dùng phương pháp \\textbf{thu thập từ nguồn có sẵn} (tra cứu trực tiếp bảng số nguyên tố đã được công bố trong sách giáo khoa).\n'
        '\\item Mục tiêu $3$: Với $10$ hình vẽ đa giác, dùng phương pháp \\textbf{quan sát} (kết hợp ê ke kiểm tra và đếm từng loại góc); còn với ý kiến $35$ bạn về phương pháp giải ưa thích, dùng phương pháp \\textbf{lập phiếu hỏi} để từng bạn đánh dấu lựa chọn.\n'
        '\\end{enumEX}'
    ) % n_toss
    return _p4_wrap(noidungcauhoi, loigiai)

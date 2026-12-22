# -*- coding: utf-8 -*-
"""
Created on Wed Dec 18 17:27:56 2024

@author: Pham Ngoc Chien
"""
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

import google.generativeai as genai
from sympy.abc import x, y, z, t
import sys
import os
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel, QFileDialog, QMessageBox
)
from pdf2image import convert_from_path
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings
import sys
import os
import platform
import subprocess
import hashlib
import time
from datetime import datetime, timedelta
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea
)
from PyQt5.QtWidgets import QCheckBox
from PyQt5.QtGui import QPainter, QColor, QPen
from PyQt5.QtCore import Qt, QPropertyAnimation, pyqtProperty
from functools import wraps
import re
import uuid
import json, base64
from datetime import datetime
from nacl.signing import VerifyKey
from nacl.encoding import HexEncoder
from nacl.exceptions import BadSignatureError
import sys
import numpy as np
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QPushButton, QDialog, 
    QVBoxLayout, QHBoxLayout, QTabWidget, QWidget, 
    QLabel, QSlider, QDoubleSpinBox, QGroupBox
)
from PyQt5.QtCore import Qt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D


def bt_dang19_p4_b1_c8_ds9(self):
    # Khai báo biến
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        # Dạng 19: Tung đồng xu dịch chuyển điểm trên trục số Ox
        x0 = random.choice([-2, -1, 0, 1, 2])
        n_toss = random.choice([2, 3])
        d_N = random.choice([1, 2])
        d_S = random.choice([1, 2])
        n_words = 'hai' if n_toss == 2 else 'ba'

        outcomes = list(itertools.product(['N', 'S'], repeat=n_toss))
        omega_str = '; '.join('(' + ', '.join(o) + ')' for o in outcomes)

        groups_lines = []
        coords_set = set()
        for k in range(n_toss, -1, -1):
            group = [o for o in outcomes if o.count('N') == k]
            group_str = '; '.join('(' + ', '.join(o) + ')' for o in group)
            terms = [str(x0)] if x0 != 0 else []
            for o_elem in group[0]:
                if o_elem == 'N':
                    terms.append(('+ %s' % d_N) if terms else str(d_N))
                else:
                    terms.append('- %s' % d_S)
            expr_str = ' '.join(terms)
            coord = x0 + k * d_N - (n_toss - k) * d_S
            coords_set.add(coord)
            groups_lines.append('- %s: tọa độ là $%s = %s$.' % (group_str, expr_str, coord))

        coords_sorted = sorted(coords_set)
        coords_str = '; '.join(str(c) for c in coords_sorted)

        noidungcauhoi = (
            'Một quân cờ đang đứng tại vị trí điểm $%s$ trên trục số nằm ngang. Người chơi gieo một đồng xu cân đối %s lần liên tiếp: mỗi lần đồng xu xuất hiện mặt ngửa ($N$) thì di chuyển quân cờ sang phải $%s$ đơn vị ($+%s$), mỗi lần xuất hiện mặt sấp ($S$) thì di chuyển quân cờ sang trái $%s$ đơn vị ($-%s$).\\\\\n'
            'a) Liệt kê tất cả các chuỗi kết quả có thể xảy ra sau %s lần gieo đồng xu.\\\\\n'
            'b) Xác định tọa độ cuối cùng của quân cờ trên trục số ứng với mỗi kết quả ở câu a, từ đó cho biết quân cờ có thể dừng lại ở những tọa độ nào.'
            % (x0, n_words, d_N, d_N, d_S, d_S, n_words)
        )
        loigiai = (
            '\\begin{enumEX}[a)]{1}\n'
            '\\item Không gian mẫu về chuỗi kết quả sau %s lần gieo đồng xu gồm $%s$ phần tử:\\\\\n'
            '$\\Omega = \\{%s\\}$.\n'
            '\\item Tính tọa độ cuối cùng của quân cờ cho từng trường hợp:\\\\\n'
            '%s\\\\\n'
            'Vậy sau %s lần gieo, quân cờ chỉ có thể dừng lại ở một trong các tọa độ: $%s$.\n'
            '\\end{enumEX}'
            % (n_words, len(outcomes), omega_str, '\\\\\n'.join(groups_lines), n_words, coords_str)
        )

    # Xuất câu hỏi với đáp án và lời giải
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) +
               '\\loigiai{ \n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

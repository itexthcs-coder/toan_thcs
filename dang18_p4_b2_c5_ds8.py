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


def bt_dang18_p4_b2_c5_ds8(self):
    def fmt_vn(val):
        s = str(val)
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')

    # Dạng 18 (Tự luận - Vận dụng thực tế): Phân tích dữ liệu môi trường và lựa chọn biểu đồ đa mục tiêu
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        year = random.choice([2023, 2024, 2025])
        presets = [
            (42, 28, 18, 12),
            (40, 30, 20, 10),
            (45, 25, 20, 10),
            (38, 27, 20, 15),
            (44, 26, 18, 12),
            (46, 24, 18, 12),
            (40, 28, 22, 10),
        ]
        p1, p2, p3, p4 = random.choice(presets)
        pcts = [p1, p2, p3, p4]
        names = ['Giao thông vận tải', 'Xây dựng', 'Sản xuất công nghiệp', 'Sinh hoạt dân cư']

        a1 = Decimal(p1 * 360) / Decimal(100)
        a2 = a1 + Decimal(p2 * 360) / Decimal(100)
        a3 = a2 + Decimal(p3 * 360) / Decimal(100)

        m1 = a1 / Decimal(2)
        m2 = (a1 + a2) / Decimal(2)
        m3 = (a2 + a3) / Decimal(2)
        m4 = (a3 + Decimal(360)) / Decimal(2)

        idx_q = random.choice([0, 1, 2, 3])
        p_q = pcts[idx_q]
        name_q = names[idx_q]
        ang_gt = Decimal(p_q * 360) / Decimal(100)
        s_ang_gt = fmt_vn(ang_gt.quantize(Decimal('0.1'), rounding=ROUND_HALF_UP))

        tikz_a = ("""\\begin{center}
        \\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]
        \\draw[line width=1pt] (0,0) circle (1.5);
        \\draw[line width=1pt] (0,0) -- (0:1.5) (0,0) -- (%s:1.5) (0,0) -- (%s:1.5) (0,0) -- (%s:1.5);
        \\node at (%s:0.9) {$%s\\%%$};
        \\node at (%s:0.9) {$%s\\%%$};
        \\node at (%s:0.95) {$%s\\%%$};
        \\node at (%s:1.05) {$%s\\%%$};
        \\node[right] at (1.9, 0.8) {Giao thông vận tải: $%s\\%%$};
        \\node[right] at (1.9, 0.25) {Xây dựng: $%s\\%%$};
        \\node[right] at (1.9, -0.3) {Sản xuất công nghiệp: $%s\\%%$};
        \\node[right] at (1.9, -0.85) {Sinh hoạt dân cư: $%s\\%%$};
        \\end{tikzpicture}
        \\end{center}""" % (
            str(a1), str(a2), str(a3),
            str(m1), p1, str(m2), p2, str(m3), p3, str(m4), p4,
            p1, p2, p3, p4
        ))

        noidungcauhoi = ("""Sở Tài nguyên và Môi trường một thành phố thực hiện hai khảo sát:\\\\
        - \\textbf{Khảo sát 1:} Đo nồng độ bụi mịn $\\text{PM}_{2,5}$ trung bình hằng tháng (đơn vị: $\\mu\\text{g/m}^3$) tại trạm quan trắc trung tâm liên tục trong $12$ tháng của năm $%s$.\\\\
        - \\textbf{Khảo sát 2:} Phân tích thành phần nguồn phát thải bụi mịn tại thành phố gồm: Giao thông vận tải ($%s\\%%$), Xây dựng ($%s\\%%$), Sản xuất công nghiệp ($%s\\%%$) và Sinh hoạt dân cư ($%s\\%%$).\\\\
        a) Với mỗi khảo sát trên, hãy chọn loại biểu đồ phù hợp nhất và giải thích lí do lựa chọn.\\\\
        b) Vẽ biểu đồ cho Khảo sát 2 và tính số đo góc ở tâm của hình quạt biểu diễn nguồn phát thải từ %s.""" % (
            year, p1, p2, p3, p4, name_q
        ))

        loigiai = ("""\\begin{enumEX}[a)]{1}
        \\item - \\textbf{Khảo sát 1} nên dùng \\textbf{biểu đồ đoạn thẳng} vì mục đích là theo dõi sự thay đổi (xu hướng tăng, giảm) của nồng độ bụi mịn qua $12$ mốc thời gian liên tục trong năm.\\\\
        - \\textbf{Khảo sát 2} nên dùng \\textbf{biểu đồ hình quạt tròn} vì mục đích là biểu diễn cơ cấu tỉ lệ phần trăm của từng nguồn phát thải trong tổng thể ($100\\%%$).
        \\item Số đo góc ở tâm của hình quạt biểu diễn nguồn phát thải từ %s là:
        $$360^\\circ \\cdot %s\\%% = %s^\\circ.$$
        Biểu đồ hình quạt tròn biểu diễn Khảo sát 2:%s
        \\end{enumEX}""" % (name_q, p_q, s_ang_gt, tikz_a))

    # Xuất câu tự luận
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n\\loigiai{ \n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

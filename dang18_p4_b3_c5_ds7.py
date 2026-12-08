# -*- coding: utf-8 -*-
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
import re
import pyperclip
import warnings
warnings.filterwarnings("ignore", category=FutureWarning)
from sympy.abc import x, y, z, t
from math import degrees
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter
from sympy import simplify, collect
from itertools import combinations
import itertools
from PyQt5.QtCore import QSettings

def fmt_vn(val):
    if isinstance(val, Decimal):
        s = str(val)
    elif isinstance(val, float):
        s = ('%.6f' % val).rstrip('0').rstrip('.')
    else:
        s = str(val)
    return s.replace('.', ',')
def bt_dang18_p4_b3_c5_ds7(self):
    # Dạng 18: Kinh tế nông nghiệp – Phân tích biến động giá nông sản và quyết định xuất bán
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        g1 = randint(65, 70)
        g2 = g1 + randint(4, 6)
        g3 = g2 + randint(8, 11)
        g4 = choice([80, 90, 95, 100])
        while g4 <= g3 + 10:
            g4 += 5
        tang_max = choice([19, 20, 22, 24, 25])
        g5 = g4 + tang_max
        giam_6 = randint(5, 8)
        g6 = g5 - giam_6
        
        tan = randint(2, 5)
        kg = tan * 1000
        chenh_tien = kg * giam_6
        trieu_dong = Decimal(chenh_tien) / Decimal(1000)
        
        pct_raw = Decimal(tang_max * 100) / Decimal(g4)
        pct_round = pct_raw.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        
        bang = (
            '\\begin{center}\n'
            '\\begin{tabular}{|c|c|c|c|c|c|c|}\n'
            '\\hline\n'
            'Tháng & Tháng $1$ & Tháng $2$ & Tháng $3$ & Tháng $4$ & Tháng $5$ & Tháng $6$ \\\\ \\hline\n'
            'Giá cà phê (nghìn đồng/kg) & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ & $%s$ \\\\ \\hline\n'
            '\\end{tabular}\n'
            '\\end{center}'
        ) % (g1, g2, g3, g4, g5, g6)
        
        noidungcauhoi = (
            '''Bảng dưới đây ghi nhận giá thu mua cà phê nhân xô tại một tỉnh Tây Nguyên (đơn vị: nghìn đồng/kg) qua $6$ tháng đầu năm:%s
\\begin{enumEX}[a)]{1}
\\item Giai đoạn từ tháng mấy đến tháng mấy giá cà phê tăng mạnh nhất? Tăng bao nhiêu phần trăm (làm tròn kết quả đến chữ số thập phân thứ hai)?
\\item Một hộ nông dân còn tồn kho $%s$ tấn cà phê vào đầu tháng $5$. Nếu hộ đó bán hết vào tháng $5$ thay vì đợi đến tháng $6$ thì doanh thu chênh lệch bao nhiêu triệu đồng? Dựa vào xu hướng biến động của biểu đồ đoạn thẳng ở tháng $5$--$6$, em hãy đưa ra lời khuyên ngắn gọn cho hộ nông dân.
\\end{enumEX}'''
            % (bang, tan)
        )
        
        loigiai = (
            '''\\begin{enumEX}[a)]{1}
\\item Mức tăng giá cà phê qua các tháng liên tiếp là:\\\\*
- Từ tháng $1$ sang tháng $2$: $%s - %s = %s$ (nghìn đồng/kg);\\\\*
- Từ tháng $2$ sang tháng $3$: $%s - %s = %s$ (nghìn đồng/kg);\\\\*
- Từ tháng $3$ sang tháng $4$: $%s - %s = %s$ (nghìn đồng/kg);\\\\*
- Từ tháng $4$ sang tháng $5$: $%s - %s = %s$ (nghìn đồng/kg);\\\\*
- Từ tháng $5$ sang tháng $6$: giảm $%s - %s = %s$ (nghìn đồng/kg).\\\\*
Vậy giai đoạn từ tháng $4$ đến tháng $5$ giá cà phê tăng mạnh nhất (tăng $%s$ nghìn đồng/kg).\\\\*
Tỉ lệ phần trăm tăng trong giai đoạn này là:\\\\*
$\\dfrac{%s}{%s} \\cdot 100\\%% \\approx %s\\%%$.
\\item Đổi $%s$ tấn $= %s\\text{ kg}$.\\\\*
Nếu bán hết vào tháng $5$ thay vì đợi đến tháng $6$, doanh thu của hộ nông dân chênh lệch là:\\\\*
$%s \\cdot (%s - %s) = %s \\cdot %s = %s$ (nghìn đồng) $= %s$ (triệu đồng).\\\\*
\\textbf{Lời khuyên:} Đường biểu diễn trên biểu đồ đoạn thẳng đã đạt đỉnh ở tháng $5$ và bắt đầu quay đầu giảm ở tháng $6$. Hộ nông dân nên chủ động xuất bán từng phần để chốt mức giá tốt, tránh tâm lý găm hàng chờ đợi gây rủi ro nếu giá tiếp tục điều chỉnh giảm sâu hơn.
\\end{enumEX}'''
            % (
                g2, g1, g2 - g1,
                g3, g2, g3 - g2,
                g4, g3, g4 - g3,
                g5, g4, tang_max,
                g5, g6, giam_6,
                tang_max,
                tang_max, g4, fmt_vn(pct_round),
                tan, kg,
                kg, g5, g6, kg, giam_6, chenh_tien, fmt_vn(trieu_dong)
            )
        )
        content = (
            '\\begin{minipage}{\\textwidth}\n'
            '\\begin{ex}\n' +
            str(noidungcauhoi) + '\n\\loigiai{\n' + str(loigiai) + '\n}\n'
            '\\end{ex}\n\\end{minipage}\n\n'
        )
        return content

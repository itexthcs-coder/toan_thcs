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
### CÔNG CỤ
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


def bt_dang18_p4_b2_c7_ds9(self):
    def fmt_vn(val):
        s = str(val)
        if '.' in s:
            s = s.rstrip('0').rstrip('.')
        return s.replace('.', ',')

    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        n = random.choice([80, 100, 120, 160, 200])
        pct_presets = [
            (45, 40, 15),
            (50, 35, 15),
            (40, 35, 25),
            (55, 30, 15),
            (45, 35, 20),
            (50, 30, 20),
        ]
        p1, p2, p3 = random.choice(pct_presets)
        c1 = n * p1 // 100
        c2 = n * p2 // 100
        c3 = n - c1 - c2

        ang1 = fmt_vn(Decimal(p1 * 360) / Decimal(100))
        ang2 = fmt_vn(Decimal(p2 * 360) / Decimal(100))
        ang3 = fmt_vn(Decimal(p3 * 360) / Decimal(100))

        is_accurate = random.choice([True, False])
        if is_accurate:
            sp1, sp2, sp3 = p1, p2, p3
            sang1, sang2, sang3 = ang1, ang2, ang3
            ket_luan = (
                'Vậy biểu đồ hình quạt tròn đã biểu diễn \\textbf{hoàn toàn chính xác} dữ liệu từ biểu đồ cột.'
            )
        else:
            # Introduce a plausible mistake in percentage/angle for Mức Đạt & Mức Chưa đạt
            sp1, sp2, sp3 = p1, p2 - 5, p3 + 5
            sang1 = ang1
            sang2 = fmt_vn(Decimal(sp2 * 360) / Decimal(100))
            sang3 = fmt_vn(Decimal(sp3 * 360) / Decimal(100))
            ket_luan = (
                'Đối chiếu với chú giải trên biểu đồ hình quạt tròn ($%s\\%%$; $%s\\%%$; $%s\\%%$ và số đo cung $%s^\\circ$; $%s^\\circ$; $%s^\\circ$), ta thấy số liệu của Mức Đạt và Mức Chưa đạt bị sai lệch. Vậy biểu đồ hình quạt tròn biểu diễn \\textbf{chưa chính xác} dữ liệu từ biểu đồ cột.' % (
                    sp1, sp2, sp3, sang1, sang2, sang3
                )
            )

        noidungcauhoi = (
            'Một báo cáo thống kê về kết quả kiểm tra thể lực của $%s$ học sinh khối $9$ đưa ra hai biểu diễn:\\\\ '
            '- Biểu đồ cột tần số ghi nhận: Mức Tốt ($%s$ em), Mức Đạt ($%s$ em), Mức Chưa đạt ($%s$ em).\\\\ '
            '- Biểu đồ hình quạt tròn đi kèm ghi chú giải: Mức Tốt ($%s\\%%$), Mức Đạt ($%s\\%%$), Mức Chưa đạt ($%s\\%%$), với số đo cung lần lượt là $%s^\\circ$, $%s^\\circ$ và $%s^\\circ$.\\\\ '
            'Hãy kiểm tra xem biểu đồ hình quạt tròn có biểu diễn chính xác dữ liệu từ biểu đồ cột hay không. Giải thích rõ bằng phép tính.' % (
                n, c1, c2, c3, sp1, sp2, sp3, sang1, sang2, sang3
            )
        )

        loigiai = (
            'Tổng số học sinh được kiểm tra là $n = %s + %s + %s = %s$ (em).\\\\ '
            'Tần số tương đối thực tế của từng mức là:\\\\ '
            '- Mức Tốt: $\\dfrac{%s}{%s} \\cdot 100\\%% = %s\\%%$, số đo cung tương ứng là $360^\\circ \\cdot %s\\%% = %s^\\circ$.\\\\ '
            '- Mức Đạt: $\\dfrac{%s}{%s} \\cdot 100\\%% = %s\\%%$, số đo cung tương ứng là $360^\\circ \\cdot %s\\%% = %s^\\circ$.\\\\ '
            '- Mức Chưa đạt: $\\dfrac{%s}{%s} \\cdot 100\\%% = %s\\%%$, số đo cung tương ứng là $360^\\circ \\cdot %s\\%% = %s^\\circ$.\\\\ '
            '%s' % (
                c1, c2, c3, n,
                c1, n, p1, p1, ang1,
                c2, n, p2, p2, ang2,
                c3, n, p3, p3, ang3,
                ket_luan
            )
        )
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) +
               '\\loigiai{ \n' +
               str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

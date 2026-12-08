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
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, QCheckBox, QFileDialog, QVBoxLayout, QTextEdit, QPushButton, QWidget, QLabel, QLineEdit, QDialog, QAction, QMessageBox
from sympy import *
from sympy.abc import x
import sympy as sp
from sympy import symbols,sqrt,evaluate,Subs,latex, Rational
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
from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
from decimal import Decimal, ROUND_HALF_UP
def bt_dang3_p3_b1_c5_ds7(self):
    # Dạng 3: Đếm số lượng mã định danh dạng số (không phải số liệu thống kê)
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        ma_dinh_danh = [
            ('Số căn cước công dân', '00120400' + str(randint(1000, 9999))),
            ('Mã số thuế', '010892' + str(randint(1000, 9999))),
            ('Số hiệu tuyến xe buýt', '0' + str(randint(1, 9))),
            ('Số báo danh thi', '0' + str(randint(100, 999))),
            ('Số tài khoản ngân hàng', '190345' + str(randint(1000, 9999))),
            ('Mã bưu chính', str(randint(10000, 89999))),
            ('Số hiệu chuyến bay', str(randint(100, 899)))
        ]
        so_lieu_that = [
            ('Điểm kiểm tra', str(randint(5, 9)) + ',5'),
            ('Số lượng thành viên', str(randint(3, 8))),
            ('Chiều cao ($\\text{cm}$)', str(randint(145, 178))),
            ('Nhiệt độ phòng ($^\\circ\\text{C}$)', str(randint(22, 32)) + ',5'),
            ('Thời gian chạy ($\\text{giây}$)', str(randint(12, 25)))
        ]
        k_ma = randint(5, 7)
        k_so = 10 - k_ma
        chon_ma = random.sample(ma_dinh_danh, k_ma)
        chon_so = random.sample(so_lieu_that, k_so)
        ds = chon_ma + chon_so
        random.shuffle(ds)

        rows = ''
        for idx, item in enumerate(ds, 1):
            rows += '(%s) & %s & %s \\\\ \\hline ' % (idx, item[0], item[1])
        bang_tex = (
            '\\begin{center}\\begin{tabular}{|c|l|c|}\\hline '
            'STT & Nội dung thông tin & Giá trị ghi nhận \\\\ \\hline '
            '%s'
            '\\end{tabular}\\end{center}'
            % (rows)
        )
        kq_str = str(k_ma)

        noidungcauhoi = (
            '''Khi tổng hợp hồ sơ, thư ký ghi lại $10$ thông tin biểu diễn bằng các chữ số trong bảng sau: %s Có bao nhiêu thông tin trong bảng trên \\textbf{không} phải là số liệu thống kê?'''
            % (bang_tex)
        )

        loigiai = (
            '''Các dãy chữ số chỉ mang tính chất gán nhãn, định danh để phân biệt các đối tượng (không mang ý nghĩa đo lường hay cộng trừ đại số) không phải là số liệu thống kê.\\\\
Trong bảng trên, các thông tin thuộc nhóm mã định danh gồm: %s.\\\\
Vậy có tất cả $%s$ thông tin không phải là số liệu thống kê.'''
            % (', '.join([x[0] for x in chon_ma]), kq_str)
        )

        dapan = '\\shortans[0]{$%s$}\n' % (kq_str)

    content = (
        '\\begin{minipage}{\\textwidth} \n'
        '\\begin{ex}\n' +
        str(noidungcauhoi) + str(dapan) +
        '\\loigiai{ \n' + str(loigiai) + '}\n'
        '\\end{ex}\n \\end{minipage} \n\n'
    )
    return content

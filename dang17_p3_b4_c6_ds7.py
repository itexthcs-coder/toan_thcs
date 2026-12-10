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

def bt_dang17_p3_b4_c6_ds7(self):
    def fmt_num(val):
        if isinstance(val, int) or (isinstance(val, float) and val.is_integer()):
            return str(int(val))
        return str(val).replace('.', ',')

    # Dạng 17: Bài toán năng suất lao động – bổ sung nhân lực giữa chừng
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        while True:
            cn_dau = random.choice([12, 15, 16, 18, 20, 24])
            ngay_du_dinh = random.randint(14, 24)
            ngay_da_lam = random.randint(3, 6)
            ngay_con_lai_du_dinh = ngay_du_dinh - ngay_da_lam
            cn_them = random.choice([3, 4, 5, 6, 8])
            cn_sau = cn_dau + cn_them
            tong_cong_con_lai = cn_dau * ngay_con_lai_du_dinh
            if tong_cong_con_lai % cn_sau == 0:
                ngay_lam_tiep = tong_cong_con_lai // cn_sau
                tong_ngay = ngay_da_lam + ngay_lam_tiep
                kq_str = fmt_num(tong_ngay)
                if ngay_lam_tiep >= 2 and len(kq_str) <= 4:
                    break

        tabular_info = '''\\begin{center}
\\begin{tabular}{|c|c|c|}
\\hline
Giai đoạn & Số công nhân & Thời gian làm việc \\\\
\\hline
Giai đoạn 1 (đã làm) & $%s$ người & $%s$ ngày \\\\
\\hline
Giai đoạn 2 (phần việc còn lại) & $%s + %s = %s$ người & $x$ ngày \\\\
\\hline
\\end{tabular}
\\end{center}''' % (cn_dau, ngay_da_lam, cn_dau, cn_them, cn_sau)

        noidungcauhoi = ('''Một đội $%s$ công nhân dự định hoàn thành một công việc trong $%s\\text{ ngày}$. Sau khi cùng nhau làm được $%s\\text{ ngày}$, đội được bổ sung thêm $%s$ công nhân nữa (năng suất lao động của mỗi người là như nhau). Hỏi đội hoàn thành toàn bộ công việc đó trong tổng cộng bao nhiêu ngày?%s'''
                         % (cn_dau, ngay_du_dinh, ngay_da_lam, cn_them, tabular_info))

        loigiai = ('''Sau khi làm được $%s\\text{ ngày}$, theo dự định ban đầu thì $%s$ công nhân sẽ hoàn thành phần công việc còn lại trong:\\\\
$%s - %s = %s\\text{ (ngày)}$.\\\\
Sau khi bổ sung thêm $%s$ công nhân, tổng số công nhân làm phần việc còn lại là:\\\\
$%s + %s = %s\\text{ (công nhân)}$.\\\\
Gọi $x$ (ngày) là thời gian để $%s$ công nhân hoàn thành phần công việc còn lại ($x > 0$).\\\\
Vì năng suất mỗi công nhân như nhau nên số công nhân và thời gian hoàn thành cùng một phần công việc là hai đại lượng tỉ lệ nghịch. Do đó ta có:\\\\
$%s \\cdot x = %s \\cdot %s \\Rightarrow x = \\dfrac{%s \\cdot %s}{%s} = %s\\text{ (ngày)}$.\\\\
Vậy tổng thời gian đội hoàn thành toàn bộ công việc là: $%s + %s = %s\\text{ (ngày)}$.'''
                   % (ngay_da_lam, cn_dau,
                      ngay_du_dinh, ngay_da_lam, ngay_con_lai_du_dinh,
                      cn_them, cn_dau, cn_them, cn_sau,
                      cn_sau,
                      cn_sau, cn_dau, ngay_con_lai_du_dinh, cn_dau, ngay_con_lai_du_dinh, cn_sau, ngay_lam_tiep,
                      ngay_da_lam, ngay_lam_tiep, kq_str))

        dapan = '\\shortans[0]{$%s$}\n' % (kq_str)

    # Xuất câu trắc nghiệm trả lời ngắn chuẩn @sa
    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) +
               str(dapan) +
               '\\loigiai{ \n' +
               str(loigiai) +
               '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

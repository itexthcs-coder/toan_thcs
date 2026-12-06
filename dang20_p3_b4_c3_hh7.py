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

def bt_dang20_p3_b4_c3_hh7(self):
    # Dạng 20 (Ứng dụng thực tế): Vận dụng dấu hiệu nhận biết hai đường thẳng song song để hiệu chỉnh sai số góc trong cơ khí
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        goc_chuan = Decimal(str(random.choice([40, 42, 43.5, 45, 48, 52.5, 55])))
        sai_so = Decimal(str(random.choice([-3.5, -2.5, -1.5, 1.5, 2.5, 3.5])))
        goc_do_duoc = goc_chuan - sai_so
        # Cần điều chỉnh một lượng = goc_chuan - goc_do_duoc = sai_so
        g_chuan_str = str(goc_chuan).replace('.', ',')
        g_do_str = str(goc_do_duoc).replace('.', ',')
        kq_str = str(sai_so).replace('.', ',')

        hinh_ve = (
            "\\begin{center}\n"
            "\\begin{tikzpicture}[scale=1, font=\\footnotesize, line join=round, line cap=round, >=stealth]\n"
            "\\coordinate (A) at (0,2.2);\n"
            "\\coordinate (B) at (3.2,2.2);\n"
            "\\coordinate (C) at (1.5,0);\n"
            "\\coordinate (D) at (4.7,0);\n"
            "\\draw[line width=1pt] (A)--(B)--(C)--(D);\n"
            "\\fill (A) circle (1pt) node[left] {$A$};\n"
            "\\fill (B) circle (1pt) node[above right] {$B$};\n"
            "\\fill (C) circle (1pt) node[below left] {$C$};\n"
            "\\fill (D) circle (1pt) node[right] {$D$};\n"
            "\\end{tikzpicture}\n"
            "\\end{center}"
        )

        noidungcauhoi = (
            "Một khung thép hình chữ $Z$ được hàn từ ba thanh thép thẳng $AB, BC, CD$ sao cho thanh $AB$ song song với thanh $CD$ "
            "(hai thanh nằm về hai phía của thanh nối $BC$). Góc tạo bởi thanh $AB$ và $BC$ là $\\widehat{ABC} = %s^\\circ$. "
            "Do sai số kĩ thuật khi hàn, góc tạo bởi thanh $BC$ và $CD$ đo được là $\\widehat{BCD} = %s^\\circ$. "
            "Hỏi người thợ hàn cần điều chỉnh góc tại đỉnh $C$ thay đổi một lượng bao nhiêu độ (ghi số âm nếu cần giảm góc, số dương nếu cần tăng góc) "
            "để đảm bảo thanh $AB$ song song tuyệt đối với thanh $CD$?\n%s"
            % (g_chuan_str, g_do_str, hinh_ve)
        )

        hanh_dong = "tăng thêm" if sai_so > 0 else "giảm bớt"
        tri_tuyet_doi = str(abs(sai_so)).replace('.', ',')

        loigiai = (
            "Vì thanh $AB$ và thanh $CD$ nằm về hai phía của thanh nối $BC$ nên $\\widehat{ABC}$ và $\\widehat{BCD}$ là hai góc ở vị trí so le trong.\\\\*"
            "Theo định lí về dấu hiệu nhận biết hai đường thẳng song song, để $AB // CD$ thì hai góc so le trong này phải bằng nhau, tức là:\\\\*"
            "$\\widehat{BCD} = \\widehat{ABC} = %s^\\circ$.\\\\*"
            "Vì góc thực tế đo được là $%s^\\circ$ nên lượng góc cần điều chỉnh tại đỉnh $C$ là:\\\\*"
            "$%s^\\circ - %s^\\circ = %s^\\circ$ (tức là cần %s $%s^\\circ$).\\\\*"
            "Vậy số cần điền là $%s$."
            % (g_chuan_str, g_do_str, g_chuan_str, g_do_str, kq_str, hanh_dong, tri_tuyet_doi, kq_str)
        )

        dapan = '\\shortans[0]{$%s$}\n' % (str(kq_str))

    content = ('\\begin{minipage}{\\textwidth} \n' +
               '\\begin{ex}\n' +
               str(noidungcauhoi) + '\n' +
               str(dapan) +
               '\\loigiai{\n' + str(loigiai) + '}\n' +
               '\\end{ex}\n \\end{minipage} \n\n')
    return content

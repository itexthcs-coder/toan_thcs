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
#from PyQt5.QtWebEngineWidgets import QWebEngineView
#from PyQt5.QtCore import QUrl
#from sympy import latex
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
# Bổ sung các widget và core cho Splash Screen
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QDialog, QLabel, QLineEdit, 
    QPushButton, QComboBox, QCheckBox, QTextEdit, QVBoxLayout, 
    QHBoxLayout, QGridLayout, QMessageBox, QColorDialog,
    QSplashScreen, QProgressBar  # <-- BỔ SUNG 2 CÁI NÀY
)
from PyQt5.QtCore import Qt, QSettings, QThread, pyqtSignal  # <-- BỔ SUNG QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QFont
from PyQt5.QtGui import QFont, QBrush, QColor
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QSplitter, QTreeWidget, QTreeWidgetItem, QTextEdit, QLabel, 
    QSpacerItem, QSizePolicy, QStackedWidget, QPushButton, QCheckBox, QSpinBox,
    QScrollArea  # <-- Thêm mục này vào đây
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
from mpl_toolkits.mplot3d import Axes3D  # Cần cho 3D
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

def bt_dang20_p4_b1_c5_ds7(self):
    # Dạng 20 (Ứng dụng thực tế): Khảo sát thói quen phân loại rác thải tại nguồn
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        bo_ho = random.choice([
            (240, 160, 40),
            (250, 150, 40),
            (210, 140, 35)
        ])
        ho_mat_pho, ho_ngo, mau_tong = bo_ho
        tong_ho = ho_mat_pho + ho_ngo
        mau_pho = (ho_mat_pho * mau_tong) // tong_ho
        mau_ngo = (ho_ngo * mau_tong) // tong_ho

        noidungcauhoi = (
            '''Một tổ dân phố có tổng cộng $%s$ hộ gia đình, trong đó gồm $%s$ hộ sinh sống ở mặt đường lớn và $%s$ hộ sinh sống trong các ngõ nhỏ. Ban quản lí tổ dân phố muốn khảo sát thực trạng phân loại rác thải sinh hoạt tại nguồn bằng cách chọn ra $%s$ hộ gia đình đại diện để phỏng vấn.\\\\
a) Để đảm bảo tính đại diện cho cả hai khu vực dân cư, cần chọn ngẫu nhiên bao nhiêu hộ ở mặt đường lớn và bao nhiêu hộ ở trong ngõ nhỏ (theo đúng tỉ lệ số hộ của từng khu vực)?\\\\
b) Hãy thiết kế một bảng hỏi ngắn gồm $2$ câu (một câu thu thập dữ liệu định tính có thứ tự, một câu thu thập dữ liệu định lượng) và lập một mẫu bảng thống kê trống để ghi nhận kết quả của câu hỏi định tính đó trên $%s$ hộ được khảo sát.'''
            % (tong_ho, ho_mat_pho, ho_ngo, mau_tong, mau_tong)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
\\item Số hộ gia đình cần chọn ngẫu nhiên theo đúng tỉ lệ ở mỗi khu vực là:\\\\
- Số hộ ở mặt đường lớn: $%s \\cdot \\dfrac{%s}{%s} = %s$ (hộ).\\\\
- Số hộ ở trong ngõ nhỏ: $%s \\cdot \\dfrac{%s}{%s} = %s$ (hộ).\\\\
(Thực hiện đánh số danh sách từng khu vực và bốc thăm ngẫu nhiên đúng số hộ đã tính).
\\item Thiết kế bảng hỏi và mẫu bảng thống kê:\\\\
- \\textit{Câu 1 (Dữ liệu định tính có thứ tự):} ``Gia đình ông/bà thực hiện việc phân loại rác thải hữu cơ và rác tái chế tại nhà ở mức độ nào? (Luôn luôn / Thường xuyên / Thỉnh thoảng / Chưa thực hiện)''.\\\\
- \\textit{Câu 2 (Dữ liệu định lượng):} ``Trung bình mỗi ngày gia đình ông/bà thải ra khoảng bao nhiêu kilôgam rác thải sinh hoạt?''.\\\\
- \\textit{Mẫu bảng thống kê trống ghi nhận kết quả Câu 1 ($N = %s$ hộ):}
\\begin{center}
\\begin{tabular}{|c|c|c|c|c|c|}
\\hline
\\textbf{Mức độ thực hiện} & Luôn luôn & Thường xuyên & Thỉnh thoảng & Chưa thực hiện & \\textbf{Tổng} \\\\
\\hline
\\textbf{Số hộ gia đình} & & & & & $%s$ \\\\
\\hline
\\end{tabular}
\\end{center}
\\end{enumEX}'''
            % (
                mau_tong, ho_mat_pho, tong_ho, mau_pho,
                mau_tong, ho_ngo, tong_ho, mau_ngo,
                mau_tong, mau_tong
            )
        )

    content = (
        '\\begin{minipage}{\\textwidth}\n'
        '\\begin{ex}\n'
        + str(noidungcauhoi) + '\n'
        '\\loigiai{\n' + str(loigiai) + '\n}\n'
        '\\end{ex}\n'
        '\\end{minipage}\n\n'
    )
    return content

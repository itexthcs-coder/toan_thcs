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

def bt_dang16_p4_b1_c5_ds7(self):
    # Dạng 16 (Ứng dụng thực tế): Khảo sát nhu cầu mở tuyến xe buýt học đường
    lisdang = ['1']
    dang = random.choice(lisdang)
    if dang == '1':
        so_hs_ks = random.choice([80, 100, 120])

        noidungcauhoi = (
            '''Sở Giao thông Vận tải dự định mở một tuyến xe buýt trợ giá đi qua cổng trường THCS của em và muốn khảo sát nhu cầu sử dụng của học sinh toàn trường. Một nhân viên đề xuất đứng ở khu vực nhà xe đạp điện của trường để phát phiếu khảo sát cho $%s$ học sinh gửi xe tại đó.\\\\
a) Phương án lấy mẫu tại nhà xe đạp điện như trên có đảm bảo tính đại diện cho toàn trường không? Vì sao?\\\\
b) Em hãy thiết kế một phiếu khảo sát gồm $3$ câu hỏi giúp nhân viên thu thập được cả $3$ loại dữ liệu: \\textit{dữ liệu là số}, \\textit{dữ liệu không là số có thể sắp xếp thứ tự} và \\textit{dữ liệu không là số không thể sắp xếp thứ tự}.'''
            % (so_hs_ks)
        )

        loigiai = (
            '''\\begin{enumEX}[a)]{1}
\\item Phương án đứng ở nhà xe đạp điện để phát phiếu \\textbf{không đảm bảo tính đại diện} cho toàn trường.\\\\
\\textit{Giải thích:} Nhóm học sinh đi xe đạp điện đã có phương tiện chủ động nên nhu cầu đi xe buýt của họ có thể rất thấp; trong khi đó, phương án này lại bỏ sót hoàn toàn các nhóm học sinh đi bộ, đi xe đạp thường hoặc được bố mẹ đưa đón bằng xe máy — vốn là những đối tượng có nhu cầu sử dụng xe buýt cao nhất.
\\item Mẫu phiếu khảo sát gồm $3$ câu hỏi đáp ứng đủ $3$ loại dữ liệu:
\\begin{center}
\\begin{tabular}{|c|p{7.5cm}|p{4.5cm}|}
\\hline
\\textbf{Câu} & \\textbf{Nội dung câu hỏi khảo sát} & \\textbf{Loại dữ liệu thu được} \\\\
\\hline
1 & Quãng đường từ nhà bạn đến trường dài khoảng bao nhiêu kilômét? & Dữ liệu là số (số liệu) \\\\
\\hline
2 & Bạn hiện đang đến trường bằng phương tiện nào là chủ yếu? (Đi bộ / Xe đạp / Xe đạp điện / Bố mẹ đưa đón) & Dữ liệu không là số, không thể sắp xếp thứ tự \\\\
\\hline
3 & Nếu có tuyến xe buýt trợ giá đi qua cổng trường, mức độ sẵn sàng sử dụng của bạn là gì? (Rất sẵn sàng / Sẵn sàng / Phân vân / Không sử dụng) & Dữ liệu không là số, có thể sắp xếp thứ tự \\\\
\\hline
\\end{tabular}
\\end{center}
\\end{enumEX}'''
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
